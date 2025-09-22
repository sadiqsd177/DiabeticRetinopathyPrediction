@echo off
echo Starting Diabetic Retinopathy Prediction System...

echo Starting Backend Server...
start "Backend" cmd /k "cd backend && python manage.py runserver"

timeout /t 3

echo Starting Frontend Server...
start "Frontend" cmd /k "cd frontend && npm start"

echo System started! 
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to run system health check...
pause
python system_health_check.py
