@echo off
echo Starting Diabetic Retinopathy Prediction Project...

echo.
echo 1. Training ensemble model...
cd ml
python train_ensemble_model.py
cd ..

echo.
echo 2. Installing backend dependencies...
cd backend
pip install -r requirements.txt

echo.
echo 3. Running Django migrations...
python manage.py migrate

echo.
echo 4. Starting Django backend...
start cmd /k "python manage.py runserver"

echo.
echo 5. Installing frontend dependencies...
cd ..\frontend
npm install

echo.
echo 6. Starting React frontend...
start cmd /k "npm start"

echo.
echo ✅ Project started!
echo Backend: http://127.0.0.1:8000
echo Frontend: http://localhost:3000
pause