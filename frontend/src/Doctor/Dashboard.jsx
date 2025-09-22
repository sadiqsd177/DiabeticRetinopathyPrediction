import React, { useState, useEffect } from 'react';
import API from '../services/api';
import './Dashboard.css';

const DoctorDashboard = () => {
  const [patients, setPatients] = useState([]);
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedPatient, setSelectedPatient] = useState(null);

  useEffect(() => {
    fetchPatients();
    fetchPredictions();
  }, []);

  const fetchPatients = async () => {
    try {
      const response = await API.get('/patients/');
      setPatients(response.data || []);
      console.log('Patients loaded:', response.data);
    } catch (error) {
      console.error('Error fetching patients:', error);
      setPatients([]);
    }
  };

  const fetchPredictions = async () => {
    try {
      const response = await API.get('/predictions/');
      setPredictions(response.data || []);
      console.log('Predictions loaded:', response.data);
    } catch (error) {
      console.error('Error fetching predictions:', error);
      setPredictions([]);
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user_type');
    window.location.href = '/';
  };

  if (loading) return <div className="loading-container">Loading...</div>;

  return (
    <div className="dashboard-container">
      <nav className="dashboard-nav">
        <div className="nav-content">
          <h1 className="dashboard-title">🏥 Diabetic Retinopathy Prediction System</h1>
          <div style={{display: 'flex', alignItems: 'center', gap: '15px'}}>
            <span style={{color: '#666', fontSize: '14px'}}>Dr. Dashboard</span>
            <button onClick={handleLogout} className="logout-button">
              Logout
            </button>
          </div>
        </div>
      </nav>
      
      <div className="dashboard-content">
        <div className="dashboard-grid">
          {/* Patients List */}
          <div>
            <h2 className="section-title">My Patients ({patients.length})</h2>
            <div className="card">
              <table className="table">
                <thead className="table-header">
                  <tr>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody className="table-body">
                  {patients.map((patient) => (
                    <tr key={patient.id} className={`table-row ${selectedPatient?.id === patient.id ? 'selected' : ''}`}>
                      <td className="table-cell font-medium">{patient.name}</td>
                      <td className="table-cell text-gray">{patient.email}</td>
                      <td className="table-cell">
                        <button 
                          onClick={() => setSelectedPatient(patient)}
                          className="view-details-button"
                        >
                          View Details
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Recent Predictions */}
          <div>
            <h2 className="section-title">Recent Predictions</h2>
            <div className="predictions-card">
              {predictions.length > 0 ? (
                <div className="predictions-list">
                  {predictions.slice(0, 5).map((prediction) => {
                    const severityMap = {0: 'No DR', 1: 'Mild', 2: 'Moderate', 3: 'Severe', 4: 'Proliferative'};
                    const severityClass = {0: 'severity-green', 1: 'severity-yellow', 2: 'severity-orange', 3: 'severity-red', 4: 'severity-purple'};
                    return (
                      <div key={prediction.id} className="prediction-item">
                        <div className="prediction-header">
                          <div className="prediction-info">
                            <p className="patient-name">{prediction.patient_name || 'Unknown Patient'}</p>
                            <p className="severity-text">
                              {severityMap[prediction.result] || 'Unknown'}
                            </p>
                            <p className="prediction-date">
                              {new Date(prediction.created_at).toLocaleDateString()}
                            </p>
                          </div>
                          <span className={`severity-badge ${severityClass[prediction.result]}`}>
                            Score: {prediction.result}
                          </span>
                        </div>
                        {prediction.doctor_feedback && (
                          <p className="feedback-text">{prediction.doctor_feedback}</p>
                        )}
                      </div>
                    );
                  })}
                </div>
              ) : (
                <p className="no-predictions">No predictions yet</p>
              )}
            </div>
          </div>
        </div>

        {/* Patient Details Modal */}
        {selectedPatient && (
          <div className="modal-overlay">
            <div className="modal-content">
              <div className="modal-header">
                <h3 className="modal-title">Patient Details: {selectedPatient.name}</h3>
                <button 
                  onClick={() => setSelectedPatient(null)}
                  className="modal-close"
                >
                  ✕
                </button>
              </div>
              <div className="modal-body">
                <p><strong>Email:</strong> {selectedPatient.email}</p>
                <p><strong>DOB:</strong> {selectedPatient.dob || 'Not provided'}</p>
                <p><strong>Patient ID:</strong> {selectedPatient.id}</p>
                
                <div className="patient-info">
                  <h4>Prediction History:</h4>
                  {predictions.filter(p => p.patient === selectedPatient.id).length > 0 ? (
                    <div className="prediction-history">
                      {predictions.filter(p => p.patient === selectedPatient.id).map(pred => (
                        <div key={pred.id} className="prediction-history-item">
                          <p><strong>Result:</strong> {pred.result} - {['No DR', 'Mild', 'Moderate', 'Severe', 'Proliferative'][pred.result]}</p>
                          <p><strong>Date:</strong> {new Date(pred.created_at).toLocaleDateString()}</p>
                          {pred.doctor_feedback && <p><strong>Feedback:</strong> {pred.doctor_feedback}</p>}
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="no-patient-predictions">No predictions for this patient</p>
                  )}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default DoctorDashboard;