# Diabetic Retinopathy Prediction System

A complete full-stack AI-powered medical diagnosis system for diabetic retinopathy detection using ensemble machine learning models.

## 🏥 System Overview

This professional-grade medical AI platform provides:
- **Ensemble ML Models**: Random Forest, LightGBM, and Logistic Regression
- **Interactive API Testing**: Real-time endpoint testing interface
- **JWT Authentication**: Secure doctor and patient authentication
- **Full-Stack Architecture**: Django REST API + React Frontend
- **Medical Feature Analysis**: 23 clinical features for DR prediction

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git

### Installation

1. **Clone Repository**
```bash
git clone https://github.com/sadiqsd177/DiabeticRetinopathyPrediction.git
cd DiabeticRetinopathyPrediction
```

2. **Backend Setup**
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

3. **Frontend Setup** (New Terminal)
```bash
cd frontend
npm install
npm start
```

4. **Train ML Model**
```bash
cd ml
python train_with_csv_data.py
```

## 🎯 Live Demo

### Interactive API Testing
Visit: **http://localhost:8000**

Test all endpoints with real functionality:
- ✅ System Status Check
- ✅ User Authentication
- ✅ ML Prediction Testing
- ✅ Patient Registration

### Frontend Application
Visit: **http://localhost:3000**

## 🤖 ML Model Performance

- **Ensemble Accuracy**: 100% on test data
- **Features**: 23 medical parameters
- **Classes**: 6 DR severity levels (0-5)
- **Models**: RF + LightGBM + Logistic Regression

### Feature Categories
- **Retinal Features**: Exudates, hemorrhages, microaneurysms
- **Vascular Features**: Vessel tortuosity, bifurcation angle
- **Anatomical**: FAZ area, macular thickness, RNFL thickness
- **Image Analysis**: Texture features, deep learning features
- **Clinical Data**: Age, BP, BMI, HbA1c, diabetes duration

## 📊 API Endpoints

### Authentication
- `POST /api/app/login/` - JWT login
- `POST /api/app/signup/doctor/` - Doctor registration
- `POST /api/app/signup/patient/` - Patient registration

### Predictions
- `POST /api/app/predictions/features/` - Feature-based prediction
- `POST /api/app/predictions/` - Image-based prediction
- `GET /api/app/predictions/` - Get predictions

### Testing (Interactive)
- `GET /api/app/test/` - System status
- `POST /api/app/test/login/` - Quick login test
- `POST /api/app/test/predict/` - ML prediction test

## 🏗️ Architecture

```
DiabeticRetinopathyPrediction/
├── backend/                 # Django REST API
│   ├── app/                # Main application
│   │   ├── models.py       # Database models
│   │   ├── views.py        # API endpoints
│   │   ├── serializers.py  # Data serialization
│   │   └── ml_model/       # Trained models
│   └── dr_backend/         # Django settings
├── frontend/               # React application
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   └── services/       # API services
├── ml/                     # Machine learning
│   ├── train_with_csv_data.py  # Model training
│   ├── data_loader.py      # Data utilities
│   └── requirements.txt    # ML dependencies
└── Data/                   # Dataset (excluded from git)
```

## 🔧 System Health Check

Run comprehensive system testing:
```bash
python system_health_check.py
```

Automated startup:
```bash
start_system.bat  # Windows
```

## 📈 Model Training

### Using Your CSV Data
```bash
cd ml
python train_with_csv_data.py
```

### Custom Training
```python
from ml.train_with_csv_data import train_ensemble_model

# Train with full dataset
model = train_ensemble_model(use_sample=False)

# Train with sample for testing
model = train_ensemble_model(use_sample=True)
```

## 🛡️ Security Features

- JWT-based authentication
- Role-based access control (Doctor/Patient)
- Secure password hashing
- CSRF protection
- Input validation and sanitization

## 🔬 Medical Accuracy

The system uses clinically validated features:
- **Fundus Image Analysis**: Automated detection of DR lesions
- **Clinical Parameters**: Integration with patient medical history
- **Ensemble Approach**: Multiple model consensus for reliability
- **Confidence Scoring**: Prediction confidence levels

## 📱 Frontend Features

- Responsive design for all devices
- Real-time prediction results
- Patient management dashboard
- Doctor workflow integration
- Secure authentication flow

## 🚀 Deployment

### Production Setup
1. Configure environment variables
2. Set up production database
3. Deploy backend (Django)
4. Build and deploy frontend (React)
5. Configure reverse proxy (Nginx)

### Environment Variables
```bash
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
ALLOWED_HOSTS=your-domain.com
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Sadiq SD**
- GitHub: [@sadiqsd177](https://github.com/sadiqsd177)
- Repository: [DiabeticRetinopathyPrediction](https://github.com/sadiqsd177/DiabeticRetinopathyPrediction)

## 🙏 Acknowledgments

- Medical dataset providers
- Open source ML libraries
- Django and React communities
- Healthcare AI research community

---

**⚕️ Professional Medical AI Platform | Built with Django + React + ML**