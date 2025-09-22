import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import API from '../services/api';
import FeaturePrediction from '../components/FeaturePrediction';

const PatientDetail = () => {
  const { id } = useParams();
  const [patient, setPatient] = useState(null);
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('history');

  useEffect(() => {
    fetchPatientDetails();
    fetchPredictions();
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  const fetchPatientDetails = async () => {
    try {
      const response = await API.get(`/patients/${id}/`);
      setPatient(response.data);
    } catch (error) {
      console.error('Error fetching patient details:', error);
    }
  };

  const fetchPredictions = async () => {
    try {
      const response = await API.get(`/predictions/?patient=${id}`);
      setPredictions(response.data);
    } catch (error) {
      console.error('Error fetching predictions:', error);
    } finally {
      setLoading(false);
    }
  };

  // Refresh predictions when switching to history tab
  useEffect(() => {
    if (activeTab === 'history') {
      fetchPredictions();
    }
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [activeTab]);

  if (loading) return <div className="flex justify-center items-center h-screen">Loading...</div>;

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-3xl font-bold mb-6">Patient Details</h1>
        
        {patient && (
          <div className="bg-white rounded-lg shadow p-6 mb-6">
            <h2 className="text-xl font-semibold mb-4">Patient Information</h2>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="font-medium">Name:</label>
                <p>{patient.name}</p>
              </div>
              <div>
                <label className="font-medium">Email:</label>
                <p>{patient.email}</p>
              </div>
              <div>
                <label className="font-medium">Date of Birth:</label>
                <p>{patient.dob || 'N/A'}</p>
              </div>
            </div>
          </div>
        )}

        {/* Tab Navigation */}
        <div className="bg-white rounded-lg shadow mb-6">
          <div className="border-b">
            <nav className="flex space-x-8 px-6">
              <button
                onClick={() => setActiveTab('history')}
                className={`py-4 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'history'
                    ? 'border-blue-500 text-blue-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700'
                }`}
              >
                Prediction History
              </button>
              <button
                onClick={() => setActiveTab('predict')}
                className={`py-4 px-1 border-b-2 font-medium text-sm ${
                  activeTab === 'predict'
                    ? 'border-blue-500 text-blue-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700'
                }`}
              >
                New Prediction
              </button>
            </nav>
          </div>
        </div>

        {/* Tab Content */}
        {activeTab === 'history' && (
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-xl font-semibold mb-4">Prediction History</h2>
            {predictions.length > 0 ? (
              <div className="space-y-4">
                {predictions.map((prediction) => (
                  <div key={prediction.id} className="border rounded p-4">
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <p><strong>Result:</strong> {prediction.result}</p>
                        <p><strong>Date:</strong> {new Date(prediction.created_at).toLocaleDateString()}</p>
                        <p><strong>Type:</strong> {prediction.uploaded_image === 'feature_based_prediction' ? 'Feature-based' : 'Image-based'}</p>
                      </div>
                      <div>
                        {prediction.doctor_feedback && (
                          <div>
                            <p><strong>Doctor Feedback:</strong></p>
                            <p className="text-gray-700">{prediction.doctor_feedback}</p>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p>No predictions found for this patient.</p>
            )}
          </div>
        )}

        {activeTab === 'predict' && (
          <FeaturePrediction patientId={id} />
        )}
      </div>
    </div>
  );
};

export default PatientDetail;