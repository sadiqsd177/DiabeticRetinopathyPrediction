# Diabetic Retinopathy Prediction - Setup Guide

## Fixed Issues ✅

1. **Backend Dependencies**: Added missing `django-cors-headers`, `scikit-learn`, `lightgbm`, `pandas`
2. **Media Settings**: Added `MEDIA_ROOT` and `MEDIA_URL` for file uploads
3. **Model Path**: Fixed model file path mismatch
4. **Import Consistency**: Fixed frontend import path inconsistencies
5. **Missing Components**: Created all missing React components
6. **Environment Variables**: Added required Django settings
7. **Duplicate Models**: Removed duplicate model definitions
8. **Ensemble Model**: Implemented RF + LightGBM + Logistic Regression ensemble
9. **Feature Prediction**: Added CSV feature-based prediction endpoint
10. **Enhanced UI**: Added tabbed interface and confidence scores

## Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Run the automated setup script
start_project.bat
```

### Option 2: Manual Setup

#### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

#### 2. Frontend Setup
```bash
cd frontend
npm install
npm start
```

#### 3. Generate Ensemble Model (Required)
```bash
cd ml
python train_ensemble_model.py
```

## Project Structure
```
DiabeticRetinopathyPrediction/
├── backend/           # Django REST API
├── frontend/          # React frontend
├── ml/               # ML training scripts
├── docker/           # Docker configuration
└── Data/             # Dataset
```

## API Endpoints
- `POST /api/app/signup/doctor/` - Doctor registration
- `POST /api/app/signup/patient/` - Patient registration
- `POST /api/app/login/` - Login
- `GET /api/app/patients/` - List patients
- `POST /api/app/predictions/` - Upload image & predict
- `POST /api/app/predictions/features/` - Feature-based prediction
- `GET /api/app/predictions/` - Get predictions
- `GET /api/app/predictions/features/` - Get feature information

## Access URLs
- Backend API: http://127.0.0.1:8000
- Frontend: http://localhost:3000
- Admin Panel: http://127.0.0.1:8000/admin

## User Types
1. **Doctor**: Can view all patients and their predictions
2. **Patient**: Can upload images and view their own results

## Features Implemented ✨

### Machine Learning
- **Ensemble Model**: RandomForest + LightGBM + Logistic Regression
- **Feature-based Prediction**: Uses CSV feature data from fundus images
- **Image-based Prediction**: Processes uploaded retinal images
- **Confidence Scores**: Provides prediction confidence levels

### User Interface
- **Doctor Dashboard**: Patient management and prediction tools
- **Patient Portal**: View results and upload images
- **Tabbed Interface**: Switch between history and new predictions
- **Responsive Design**: Works on desktop and mobile

### Backend
- **Role-based Access**: Separate doctor/patient permissions
- **MongoDB Integration**: Scalable NoSQL database
- **File Upload**: Secure image storage
- **RESTful API**: Clean API design

## Notes
- Ensemble model provides higher accuracy than single models
- Feature extraction from images is simplified (replace with actual medical features)
- MongoDB Atlas is configured for data storage
- File uploads are stored locally in `backend/media/`

## Troubleshooting
1. **CORS Issues**: Ensure `django-cors-headers` is installed
2. **Model Not Found**: Run `python ml/train_simple_model.py`
3. **Import Errors**: Check all dependencies are installed
4. **Database Issues**: Verify MongoDB connection string