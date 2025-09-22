import React, { useState, useEffect } from 'react';
import API from '../services/api';

const PatientResults = () => {
  const [predictions, setPredictions] = useState([]);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPredictions();
  }, []);

  const fetchPredictions = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await API.get(`/predictions/?patient=${token}`);
      setPredictions(response.data);
    } catch (error) {
      console.error('Error fetching predictions:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    e.preventDefault();
    if (!selectedFile) return;

    setUploading(true);
    const formData = new FormData();
    formData.append('uploaded_image', selectedFile);
    formData.append('patient', localStorage.getItem('token'));

    try {
      const response = await API.post('/predictions/', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      const { result, confidence, severity } = response.data;
      alert(`Prediction Result: ${severity} (Score: ${result}, Confidence: ${(confidence * 100).toFixed(1)}%)`);
      fetchPredictions(); // Refresh predictions
      setSelectedFile(null);
    } catch (error) {
      alert('Error uploading image: ' + (error.response?.data?.error || 'Unknown error'));
    } finally {
      setUploading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user_type');
    window.location.href = '/';
  };

  const getSeverityText = (result) => {
    const severity = Math.round(result);
    switch (severity) {
      case 0: return 'No DR';
      case 1: return 'Mild';
      case 2: return 'Moderate';
      case 3: return 'Severe';
      case 4: return 'Proliferative DR';
      default: return 'Unknown';
    }
  };

  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-white shadow-md p-4">
        <div className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">Patient Dashboard</h1>
          <button
            onClick={handleLogout}
            className="bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600"
          >
            Logout
          </button>
        </div>
      </nav>

      <div className="container mx-auto p-6">
        <div className="bg-white rounded-lg shadow p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">Upload Retinal Image</h2>
          <form onSubmit={handleFileUpload} className="space-y-4">
            <div>
              <input
                type="file"
                accept="image/*"
                onChange={(e) => setSelectedFile(e.target.files[0])}
                className="block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100"
              />
            </div>
            <button
              type="submit"
              disabled={!selectedFile || uploading}
              className="bg-blue-500 text-white px-6 py-2 rounded hover:bg-blue-600 disabled:bg-gray-400"
            >
              {uploading ? 'Uploading...' : 'Upload & Predict'}
            </button>
          </form>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-semibold mb-4">Your Results</h2>
          {loading ? (
            <p>Loading...</p>
          ) : predictions.length > 0 ? (
            <div className="space-y-4">
              {predictions.map((prediction) => (
                <div key={prediction.id} className="border rounded p-4">
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <p><strong>Date:</strong> {new Date(prediction.created_at).toLocaleDateString()}</p>
                      <p><strong>Severity:</strong> {getSeverityText(prediction.result)}</p>
                      <p><strong>Score:</strong> {prediction.result}</p>
                    </div>
                    <div>
                      {prediction.doctor_feedback && (
                        <div>
                          <p><strong>Doctor's Feedback:</strong></p>
                          <p className="text-gray-700">{prediction.doctor_feedback}</p>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p>No results yet. Upload an image to get started.</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default PatientResults;