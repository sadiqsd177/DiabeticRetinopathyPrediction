#!/usr/bin/env python3
"""
Setup demo data for diabetic retinopathy prediction system
"""
import os
import sys
import subprocess

def run_command(cmd, cwd=None):
    """Run command and return success status"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {cmd}")
            return True
        else:
            print(f"❌ {cmd} - {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {cmd} - {e}")
        return False

def main():
    print("🚀 Setting up Diabetic Retinopathy Demo...")
    
    # 1. Install Python dependencies
    print("\n1. Installing ML dependencies...")
    run_command("pip install pandas numpy scikit-learn lightgbm joblib openpyxl", "ml")
    
    # 2. Train model with CSV data
    print("\n2. Training model with your data...")
    if os.path.exists("ml/train_with_csv_data.py"):
        run_command("python train_with_csv_data.py", "ml")
    
    # 3. Create sample users and data
    print("\n3. Creating sample users and data...")
    run_command("python create_sample_data.py", "backend")
    
    print("\n🎉 Setup complete!")
    print("\n📋 LOGIN CREDENTIALS:")
    print("=" * 50)
    print("DOCTOR LOGIN:")
    print("Email: doctor@test.com")
    print("Password: doctor123")
    print("\nPATIENT LOGINS:")
    print("Email: patient1@test.com | Password: patient123")
    print("Email: patient2@test.com | Password: patient123") 
    print("Email: patient3@test.com | Password: patient123")
    print("=" * 50)
    print("\n🚀 To start the application:")
    print("Backend: cd backend && python manage.py runserver")
    print("Frontend: cd frontend && npm start")

if __name__ == "__main__":
    main()