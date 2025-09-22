@echo off
echo 🚀 Starting Complete Diabetic Retinopathy Prediction System
echo ============================================================

echo.
echo 📋 LOGIN CREDENTIALS:
echo Doctor: doctor@test.com / doctor123
echo Patient: patient1@test.com / patient123
echo.

echo 🔧 Starting Backend Server...
cd backend
start "Backend Server" cmd /k "python manage.py runserver"

echo ⏳ Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo 🌐 Starting Frontend Server...
cd ..\frontend
start "Frontend Server" cmd /k "npm start"

echo ✅ System Started Successfully!
echo.
echo 📍 Access URLs:
echo - Frontend: http://localhost:3000
echo - Backend API: http://127.0.0.1:8000/api/app/
echo.
echo 🎯 Ready to use! Login with the credentials above.
pause