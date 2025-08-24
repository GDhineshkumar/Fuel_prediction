# FuelBlend AI - Full-Stack Application

A comprehensive full-stack application for predicting fuel blend properties using machine learning, featuring a React frontend with FastAPI backend and MySQL database integration.

## 🚀 Features

- **AI-Powered Predictions**: Machine learning model for fuel blend property prediction
- **User Authentication**: JWT-based authentication system
- **Interactive Dashboard**: Real-time prediction results with charts and visualizations
- **Data Persistence**: MySQL database for user data and prediction history
- **CSV Export**: Download prediction results as CSV files
- **Modern UI**: Beautiful React interface with Tailwind CSS and Framer Motion
- **Responsive Design**: Works seamlessly on desktop and mobile devices

## 🏗️ Architecture

```
Frontend (React + Next.js) ↔ Backend (FastAPI) ↔ ML Model ↔ MySQL Database
```

- **Frontend**: React 18, Next.js 15, Tailwind CSS, shadcn/ui, Framer Motion
- **Backend**: FastAPI, SQLAlchemy, JWT authentication
- **ML Model**: scikit-learn, joblib, pandas, numpy
- **Database**: MySQL with user and prediction tables

## 📋 Prerequisites

- **Node.js** (v18 or higher)
- **Python** (v3.8 or higher)
- **MySQL** (v8.0 or higher)
- **Git**

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd CTS
```

### 2. Backend Setup

#### Install Python Dependencies

```bash
cd Backend
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### Configure Environment Variables

Create a `.env` file in the `Backend/` directory:

```env
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=mysql+mysqlconnector://root:root@localhost:3306/fuelblend_db
```

#### Setup Database

1. Start MySQL server
2. Run the database setup script:

```bash
python setup_database.py
```

#### Start Backend Server

```bash
# From the Backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at: http://localhost:8000
API documentation: http://localhost:8000/docs

### 3. Frontend Setup

#### Install Node.js Dependencies

```bash
cd Frontend
npm install
```

#### Configure Environment Variables

Create a `.env.local` file in the `Frontend/` directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=FuelBlend AI
```

#### Start Frontend Development Server

```bash
npm run dev
```

The frontend will be available at: http://localhost:3000

## 🎯 Usage

### 1. User Registration & Authentication

1. Visit http://localhost:3000
2. Click "Login" to open the authentication modal
3. Register with your email and password
4. You'll be automatically logged in after registration

### 2. Making Predictions

1. **Manual Input**: Enter component fractions and properties manually
2. **File Upload**: Upload CSV or JSON files with blend data
3. **JSON Input**: Paste JSON data directly

### 3. Viewing Results

- **Property Cards**: Individual property predictions with icons
- **Charts**: Interactive bar charts and pie charts
- **Metrics**: Model performance indicators (R², RMSE, etc.)
- **Download**: Export results as CSV

## 📊 API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/token` - User login (JWT token)

### Predictions
- `POST /api/predict/fuel` - Fuel blend property prediction (requires authentication)

### Health Check
- `GET /health` - API health status

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Predictions Table
```sql
CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    input_data TEXT NOT NULL,
    prediction_results TEXT NOT NULL,
    model_metrics TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## 🔧 Configuration

### Backend Configuration

The backend uses environment variables for configuration:

- `SECRET_KEY`: JWT secret key
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `DATABASE_URL`: MySQL connection string

### Frontend Configuration

The frontend uses Next.js environment variables:

- `NEXT_PUBLIC_API_URL`: Backend API URL
- `NEXT_PUBLIC_APP_NAME`: Application name

## 🚀 Deployment

### Backend Deployment

1. Set up a production MySQL database
2. Update environment variables for production
3. Use a production WSGI server (e.g., Gunicorn)
4. Set up reverse proxy (e.g., Nginx)

### Frontend Deployment

1. Build the application: `npm run build`
2. Deploy to Vercel, Netlify, or your preferred hosting service
3. Update environment variables for production

## 🧪 Testing

### Backend Testing

```bash
cd Backend
pytest
```

### Frontend Testing

```bash
cd Frontend
npm test
```

## 📁 Project Structure

```
CTS/
├── Backend/
│   ├── app/
│   │   ├── models/          # ML model files
│   │   ├── routes/          # API routes
│   │   ├── auth.py          # Authentication logic
│   │   ├── config.py        # Configuration
│   │   ├── crud.py          # Database operations
│   │   ├── database.py      # Database connection
│   │   ├── main.py          # FastAPI app
│   │   ├── ml_service.py    # ML model service
│   │   ├── models.py        # SQLAlchemy models
│   │   └── schemas.py       # Pydantic schemas
│   ├── requirements.txt     # Python dependencies
│   └── setup_database.py    # Database setup script
├── Frontend/
│   ├── app/                 # Next.js app directory
│   ├── components/          # React components
│   ├── hooks/               # Custom React hooks
│   ├── lib/                 # Utility functions
│   └── package.json         # Node.js dependencies
└── Model/                   # ML model training files
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at http://localhost:8000/docs
- Review the code comments for implementation details

## 🔄 Updates

- **v1.0.0**: Initial release with full-stack integration
- Complete authentication system
- ML model integration
- Interactive dashboard
- Database persistence
- CSV export functionality 