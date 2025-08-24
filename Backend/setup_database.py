#!/usr/bin/env python3
"""
Database setup script for FuelBlend AI
This script creates the database and tables needed for the application.
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('env')

def create_database():
    """Create the database if it doesn't exist"""
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root"
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            db_name = "fuelblend_db"
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
            print(f"✅ Database '{db_name}' created successfully")
            
            # Use the database
            cursor.execute(f"USE {db_name}")
            
            # Create users table
            users_table = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                username VARCHAR(100) UNIQUE NOT NULL,
                hashed_password VARCHAR(255) NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
            cursor.execute(users_table)
            print("✅ Users table created successfully")
            
            # Create predictions table
            predictions_table = """
            CREATE TABLE IF NOT EXISTS predictions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                input_data TEXT NOT NULL,
                prediction_results TEXT NOT NULL,
                model_metrics TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
            """
            cursor.execute(predictions_table)
            print("✅ Predictions table created successfully")
            
            connection.commit()
            print("✅ Database setup completed successfully!")
            
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("✅ Database connection closed")

if __name__ == "__main__":
    print("🚀 Setting up FuelBlend AI database...")
    create_database() 