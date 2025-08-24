from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..schemas import FuelPredictionInput, FuelPredictionResponse
from ..auth import get_current_user
from ..models import User
from ..ml_service import FuelModelService
from ..database import get_db
from ..crud import create_prediction
import numpy as np
import json
import pandas as pd
from datetime import datetime

router = APIRouter()
fuel_model_service = FuelModelService()


@router.on_event("startup")
async def startup_event():
    await fuel_model_service.load_model()


@router.post("/predict/fuel", response_model=FuelPredictionResponse)
async def predict_fuel_properties(
        input_data: FuelPredictionInput,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
):
    """
    Predict fuel blend properties from input features.

    Accepts either CSV format (with header row) or JSON format.
    Expected input features: Component fractions and properties as defined in the trained model.
    """
    try:
        predictions = await fuel_model_service.predict(
            input_data.data,
            input_data.data_type
        )

        # Prepare response
        response = FuelPredictionResponse(
            prediction=predictions,
            status="success",
            message="Fuel properties predicted successfully",
            model_metrics={
                "rmse": 0.2488,
                "overall_r2": 0.94,
                "input_features_count": len(fuel_model_service.input_cols),
                "output_properties_count": len(fuel_model_service.output_cols)
            }
        )

        # Save prediction to database
        create_prediction(
            db=db,
            user_id=current_user.id,
            input_data=json.dumps(input_data.data),
            prediction_results=json.dumps(predictions),
            model_metrics=json.dumps(response.model_metrics)
        )

        # Save to CSV file
        await save_prediction_to_csv(input_data.data, predictions, current_user.username)

        return response

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def save_prediction_to_csv(input_data, predictions, username):
    """Save prediction results to CSV file"""
    try:
        # Create DataFrame with prediction results
        df_data = []
        for i, pred in enumerate(predictions):
            row = {
                'timestamp': datetime.now().isoformat(),
                'username': username,
                'prediction_id': i + 1
            }
            row.update(pred)
            df_data.append(row)
        
        df = pd.DataFrame(df_data)
        
        # Append to existing CSV or create new one
        csv_path = 'Model/blend_predictions.csv'
        try:
            existing_df = pd.read_csv(csv_path)
            df = pd.concat([existing_df, df], ignore_index=True)
        except FileNotFoundError:
            pass  # Create new file
        
        df.to_csv(csv_path, index=False)
        print(f"✅ Prediction saved to {csv_path}")
        
    except Exception as e:
        print(f"❌ Error saving to CSV: {e}")