@echo off
set MONGO_URI=mongodb://localhost:27017/dr_db
set REACT_APP_API_BASE_URL=http://localhost:8000
start cmd /k "cd backend && python manage.py runserver 0.0.0.0:8000"
start cmd /k "cd frontend && npm start"
