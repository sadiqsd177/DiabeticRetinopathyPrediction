#!/usr/bin/env python3
"""
Complete System Health Check for Diabetic Retinopathy Prediction
Tests: Database, Models, APIs, Frontend Integration
"""
import os
import requests
import json
import sqlite3
from pathlib import Path

class SystemHealthChecker:
    def __init__(self):
        self.base_url = "http://localhost:8000"
        self.api_url = f"{self.base_url}/api/app"
        self.issues = []
        self.passed = []
    
    def log_issue(self, test, issue):
        self.issues.append(f"FAIL {test}: {issue}")
        print(f"FAIL {test}: {issue}")
    
    def log_pass(self, test, message="OK"):
        self.passed.append(f"PASS {test}: {message}")
        print(f"PASS {test}: {message}")
    
    def check_backend_server(self):
        """Check if backend server is running"""
        try:
            response = requests.get(self.base_url, timeout=5)
            if response.status_code == 200:
                self.log_pass("Backend Server", "Running")
                return True
            else:
                self.log_issue("Backend Server", f"Status {response.status_code}")
                return False
        except Exception as e:
            self.log_issue("Backend Server", f"Not running - {e}")
            return False
    
    def check_database(self):
        """Check database connection and tables"""
        db_path = Path("backend/db.sqlite3")
        if not db_path.exists():
            self.log_issue("Database", "SQLite database not found")
            return False
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check if tables exist
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = [row[0] for row in cursor.fetchall()]
            
            required_tables = ['app_doctor', 'app_patient', 'app_prediction']
            missing_tables = [t for t in required_tables if t not in tables]
            
            if missing_tables:
                self.log_issue("Database Tables", f"Missing: {missing_tables}")
            else:
                self.log_pass("Database Tables", "All required tables exist")
            
            # Check if there are any users
            cursor.execute("SELECT COUNT(*) FROM app_doctor")
            doctor_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM app_patient")
            patient_count = cursor.fetchone()[0]
            
            self.log_pass("Database Data", f"Doctors: {doctor_count}, Patients: {patient_count}")
            conn.close()
            return True
            
        except Exception as e:
            self.log_issue("Database", f"Connection error - {e}")
            return False
    
    def check_ml_model(self):
        """Check if ML model is loaded"""
        model_path = Path("backend/app/ml_model/dr_model.joblib")
        if not model_path.exists():
            self.log_issue("ML Model", "Model file not found")
            return False
        
        try:
            response = requests.get(f"{self.api_url}/predictions/features/")
            if response.status_code == 200:
                data = response.json()
                features = data.get('expected_features', 0)
                self.log_pass("ML Model", f"Loaded with {features} features")
                return True
            else:
                self.log_issue("ML Model", f"API error {response.status_code}")
                return False
        except Exception as e:
            self.log_issue("ML Model", f"API connection error - {e}")
            return False
    
    def test_registration(self):
        """Test user registration"""
        # Test doctor registration
        doctor_data = {
            "email": "doctor@test.com",
            "password": "testpass123",
            "name": "Test Doctor"
        }
        
        try:
            response = requests.post(f"{self.api_url}/signup/doctor/", json=doctor_data)
            if response.status_code in [200, 201]:
                self.log_pass("Doctor Registration", "Working")
            elif response.status_code == 400:
                # User might already exist
                self.log_pass("Doctor Registration", "Endpoint working (user exists)")
            else:
                self.log_issue("Doctor Registration", f"Status {response.status_code}")
        except Exception as e:
            self.log_issue("Doctor Registration", f"Error - {e}")
        
        # Test patient registration
        patient_data = {
            "email": "patient@test.com", 
            "password": "testpass123",
            "name": "Test Patient",
            "dob": "1980-01-01"
        }
        
        try:
            response = requests.post(f"{self.api_url}/signup/patient/", json=patient_data)
            if response.status_code in [200, 201]:
                self.log_pass("Patient Registration", "Working")
            elif response.status_code == 400:
                self.log_pass("Patient Registration", "Endpoint working (user exists)")
            else:
                self.log_issue("Patient Registration", f"Status {response.status_code}")
        except Exception as e:
            self.log_issue("Patient Registration", f"Error - {e}")
    
    def test_login(self):
        """Test login functionality"""
        login_data = {
            "email": "doctor@test.com",
            "password": "testpass123"
        }
        
        try:
            response = requests.post(f"{self.api_url}/login/", json=login_data)
            if response.status_code == 200:
                data = response.json()
                if 'token' in data:
                    self.log_pass("Login", "JWT token received")
                    return data['token']
                else:
                    self.log_issue("Login", "No JWT token in response")
            else:
                self.log_issue("Login", f"Status {response.status_code}")
        except Exception as e:
            self.log_issue("Login", f"Error - {e}")
        return None
    
    def test_prediction_api(self):
        """Test ML prediction API"""
        sample_features = [
            0, 0, 0.065, 98.67, 0.386, 288.08, 101.11, 4.58, 0.68, -1.14,
            1.45, -0.23, 0.72, 31, 138, 79, 21.48, 6.53, 15, 1, 0
        ]
        
        prediction_data = {
            "patient": "test_patient_id",
            "features": sample_features
        }
        
        try:
            response = requests.post(f"{self.api_url}/predictions/features/", json=prediction_data)
            if response.status_code == 200:
                data = response.json()
                result = data.get('result')
                severity = data.get('severity')
                self.log_pass("Prediction API", f"Result: {result} ({severity})")
            else:
                self.log_issue("Prediction API", f"Status {response.status_code} - {response.text[:100]}")
        except Exception as e:
            self.log_issue("Prediction API", f"Error - {e}")
    
    def check_frontend(self):
        """Check if frontend is accessible"""
        try:
            response = requests.get("http://localhost:3000", timeout=5)
            if response.status_code == 200:
                self.log_pass("Frontend", "React app running")
            else:
                self.log_issue("Frontend", f"Status {response.status_code}")
        except Exception as e:
            self.log_issue("Frontend", f"Not running - {e}")
    
    def run_full_check(self):
        """Run complete system health check"""
        print("DIABETIC RETINOPATHY SYSTEM HEALTH CHECK")
        print("=" * 60)
        
        # Core infrastructure
        backend_ok = self.check_backend_server()
        if backend_ok:
            self.check_database()
            self.check_ml_model()
            
            # API functionality
            self.test_registration()
            self.test_login()
            self.test_prediction_api()
        
        # Frontend
        self.check_frontend()
        
        # Summary
        print("\n" + "=" * 60)
        print("SYSTEM HEALTH SUMMARY")
        print(f"PASSED: {len(self.passed)}")
        print(f"ISSUES: {len(self.issues)}")
        
        if self.issues:
            print("\nISSUES TO FIX:")
            for issue in self.issues:
                print(f"  {issue}")
        
        if len(self.issues) == 0:
            print("\nALL SYSTEMS OPERATIONAL!")
        
        return len(self.issues) == 0

if __name__ == "__main__":
    checker = SystemHealthChecker()
    checker.run_full_check()