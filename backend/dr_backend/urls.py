from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static

def root_view(request):
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Diabetic Retinopathy API - Interactive Testing</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f5f5f5; }
            .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
            .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px; margin-bottom: 30px; text-align: center; }
            .test-section { background: white; border-radius: 10px; padding: 25px; margin-bottom: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            .test-section h3 { color: #333; margin-bottom: 15px; }
            .form-group { margin-bottom: 15px; }
            .form-group label { display: block; margin-bottom: 5px; font-weight: bold; }
            .form-group input, .form-group textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
            .btn { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin-right: 10px; }
            .btn:hover { background: #0056b3; }
            .btn-success { background: #28a745; }
            .btn-success:hover { background: #1e7e34; }
            .result { margin-top: 15px; padding: 15px; border-radius: 5px; }
            .result.success { background: #d4edda; border: 1px solid #c3e6cb; color: #155724; }
            .result.error { background: #f8d7da; border: 1px solid #f5c6cb; color: #721c24; }
            .endpoint-info { background: #f8f9fa; padding: 10px; border-radius: 5px; margin-bottom: 15px; font-family: monospace; }
            .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>Diabetic Retinopathy API - Interactive Testing</h1>
                <p>Test all endpoints with real functionality</p>
            </div>
            
            <div class="grid">
                <div class="test-section">
                    <h3>System Status Test</h3>
                    <div class="endpoint-info">GET /api/app/test/</div>
                    <button class="btn" onclick="testSystemStatus()">Test System Status</button>
                    <div id="status-result" class="result" style="display:none;"></div>
                </div>
                
                <div class="test-section">
                    <h3>Quick Login Test</h3>
                    <div class="endpoint-info">POST /api/app/test/login/</div>
                    <div class="form-group">
                        <label>Email:</label>
                        <input type="email" id="login-email" value="doctor@test.com">
                    </div>
                    <div class="form-group">
                        <label>Password:</label>
                        <input type="password" id="login-password" value="testpass123">
                    </div>
                    <button class="btn btn-success" onclick="testLogin()">Test Login</button>
                    <div id="login-result" class="result" style="display:none;"></div>
                </div>
            </div>
            
            <div class="test-section">
                <h3>ML Prediction Test</h3>
                <div class="endpoint-info">POST /api/app/test/predict/</div>
                <p>Test the trained diabetic retinopathy prediction model with sample medical features:</p>
                <button class="btn btn-success" onclick="testPrediction()">Test ML Prediction</button>
                <div id="prediction-result" class="result" style="display:none;"></div>
            </div>
            
            <div class="test-section">
                <h3>Patient Registration Test</h3>
                <div class="endpoint-info">POST /api/app/signup/patient/</div>
                <div class="form-group">
                    <label>Email:</label>
                    <input type="email" id="patient-email" value="newpatient@test.com">
                </div>
                <div class="form-group">
                    <label>Name:</label>
                    <input type="text" id="patient-name" value="New Patient">
                </div>
                <div class="form-group">
                    <label>Password:</label>
                    <input type="password" id="patient-password" value="testpass123">
                </div>
                <button class="btn" onclick="testPatientSignup()">Test Patient Registration</button>
                <div id="patient-result" class="result" style="display:none;"></div>
            </div>
        </div>
        
        <script>
            async function testSystemStatus() {
                try {
                    const response = await fetch('/api/app/test/');
                    const data = await response.json();
                    document.getElementById('status-result').innerHTML = `
                        <h4>System Status:</h4>
                        <p><strong>Database:</strong> ${data.system_status.database}</p>
                        <p><strong>ML Model:</strong> ${data.system_status.ml_model}</p>
                        <p><strong>Doctors:</strong> ${data.data_counts.doctors}</p>
                        <p><strong>Patients:</strong> ${data.data_counts.patients}</p>
                        <p><strong>Predictions:</strong> ${data.data_counts.predictions}</p>
                    `;
                    document.getElementById('status-result').className = 'result success';
                    document.getElementById('status-result').style.display = 'block';
                } catch (error) {
                    document.getElementById('status-result').innerHTML = `Error: ${error.message}`;
                    document.getElementById('status-result').className = 'result error';
                    document.getElementById('status-result').style.display = 'block';
                }
            }
            
            async function testLogin() {
                try {
                    const response = await fetch('/api/app/test/login/', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            email: document.getElementById('login-email').value,
                            password: document.getElementById('login-password').value
                        })
                    });
                    const data = await response.json();
                    if (data.success) {
                        document.getElementById('login-result').innerHTML = `
                            <h4>Login Successful!</h4>
                            <p><strong>User:</strong> ${data.user_name}</p>
                            <p><strong>Type:</strong> ${data.user_type}</p>
                        `;
                        document.getElementById('login-result').className = 'result success';
                    } else {
                        document.getElementById('login-result').innerHTML = `Login Failed: ${data.message}`;
                        document.getElementById('login-result').className = 'result error';
                    }
                    document.getElementById('login-result').style.display = 'block';
                } catch (error) {
                    document.getElementById('login-result').innerHTML = `Error: ${error.message}`;
                    document.getElementById('login-result').className = 'result error';
                    document.getElementById('login-result').style.display = 'block';
                }
            }
            
            async function testPrediction() {
                try {
                    const response = await fetch('/api/app/test/predict/', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({})
                    });
                    const data = await response.json();
                    if (data.success) {
                        document.getElementById('prediction-result').innerHTML = `
                            <h4>Prediction Successful!</h4>
                            <p><strong>Result:</strong> ${data.prediction.result}</p>
                            <p><strong>Severity:</strong> ${data.prediction.severity}</p>
                            <p><strong>Confidence:</strong> ${data.prediction.confidence}</p>
                            <p><strong>Features Used:</strong> ${data.prediction.features_used}</p>
                        `;
                        document.getElementById('prediction-result').className = 'result success';
                    } else {
                        document.getElementById('prediction-result').innerHTML = `Prediction Failed: ${data.message}`;
                        document.getElementById('prediction-result').className = 'result error';
                    }
                    document.getElementById('prediction-result').style.display = 'block';
                } catch (error) {
                    document.getElementById('prediction-result').innerHTML = `Error: ${error.message}`;
                    document.getElementById('prediction-result').className = 'result error';
                    document.getElementById('prediction-result').style.display = 'block';
                }
            }
            
            async function testPatientSignup() {
                try {
                    const response = await fetch('/api/app/signup/patient/', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            email: document.getElementById('patient-email').value,
                            name: document.getElementById('patient-name').value,
                            password: document.getElementById('patient-password').value
                        })
                    });
                    const data = await response.json();
                    if (response.ok) {
                        document.getElementById('patient-result').innerHTML = `Registration Successful: ${data.message}`;
                        document.getElementById('patient-result').className = 'result success';
                    } else {
                        document.getElementById('patient-result').innerHTML = `Registration Failed: ${data.error || data.message}`;
                        document.getElementById('patient-result').className = 'result error';
                    }
                    document.getElementById('patient-result').style.display = 'block';
                } catch (error) {
                    document.getElementById('patient-result').innerHTML = `Error: ${error.message}`;
                    document.getElementById('patient-result').className = 'result error';
                    document.getElementById('patient-result').style.display = 'block';
                }
            }
        </script>
    </body>
    </html>
    """
    return HttpResponse(html_content)

urlpatterns = [
    path('', root_view, name="api_documentation"),
    path('admin/', admin.site.urls),
    path('api/core/', include('core.urls')),
    path('api/app/', include('app.urls'))
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
