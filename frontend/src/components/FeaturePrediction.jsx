import React, { useState, useEffect } from 'react';
import API from '../services/api';

const FeaturePrediction = ({ patientId }) => {
  const [features, setFeatures] = useState({});
  const [featureNames, setFeatureNames] = useState([]);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  useEffect(() => {
    fetchFeatureInfo();
  }, []);

  const fetchFeatureInfo = async () => {
    try {
      const response = await API.get('/predictions/features/');
      setFeatureNames(response.data.feature_names || []);
      // Initialize features object
      const initialFeatures = {};
      response.data.feature_names?.forEach(name => {
        initialFeatures[name] = '';
      });
      setFeatures(initialFeatures);
    } catch (error) {
      console.error('Error fetching feature info:', error);
    }
  };

  const handleFeatureChange = (featureName, value) => {
    setFeatures(prev => ({
      ...prev,
      [featureName]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const featureArray = featureNames.map(name => 
        parseFloat(features[name]) || 0
      );

      const response = await API.post('/predictions/features/', {
        patient: patientId,
        features: featureArray,
        doctor_feedback: ''
      });

      setResult(response.data);
    } catch (error) {
      alert('Error making prediction: ' + (error.response?.data?.error || 'Unknown error'));
    } finally {
      setLoading(false);
    }
  };

  const csvFeatures = [
    'exudates_count', 'hemorrhages_count', 'microaneurysms_count',
    'vessel_tortuosity', 'bifurcation_angle', 'faz_area',
    'macular_thickness', 'rnfl_thickness', 'texture_glcm_contrast',
    'texture_gabor_response', 'deep_feature_1', 'deep_feature_2',
    'deep_feature_3', 'image_quality_score', 'age', 'systolic_bp',
    'diastolic_bp', 'bmi', 'hba1c', 'diabetes_duration',
    'history_hypertension', 'smoking_status'
  ];

  const featureDescriptions = {
    'exudates_count': 'Number of exudates detected',
    'hemorrhages_count': 'Number of hemorrhages detected', 
    'microaneurysms_count': 'Number of microaneurysms detected',
    'vessel_tortuosity': 'Blood vessel tortuosity measure',
    'bifurcation_angle': 'Average vessel bifurcation angle',
    'faz_area': 'Foveal avascular zone area',
    'macular_thickness': 'Macular thickness (μm)',
    'rnfl_thickness': 'Retinal nerve fiber layer thickness (μm)',
    'texture_glcm_contrast': 'GLCM texture contrast',
    'texture_gabor_response': 'Gabor filter response',
    'deep_feature_1': 'Deep learning feature 1',
    'deep_feature_2': 'Deep learning feature 2', 
    'deep_feature_3': 'Deep learning feature 3',
    'image_quality_score': 'Image quality score (0-1)',
    'age': 'Patient age (years)',
    'systolic_bp': 'Systolic blood pressure (mmHg)',
    'diastolic_bp': 'Diastolic blood pressure (mmHg)',
    'bmi': 'Body mass index',
    'hba1c': 'HbA1c level (%)',
    'diabetes_duration': 'Diabetes duration (years)',
    'history_hypertension': 'Hypertension history (0=No, 1=Yes)',
    'smoking_status': 'Smoking status (0=Never, 1=Former, 2=Current)'
  };

  const displayFeatures = featureNames.length > 0 ? featureNames : csvFeatures;

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h3 className="text-lg font-semibold mb-4">Feature-Based Prediction</h3>
      
      {result && (
        <div className="mb-4 p-4 bg-blue-50 rounded-lg">
          <h4 className="font-semibold">Prediction Result:</h4>
          <p><strong>Severity:</strong> {result.severity}</p>
          <p><strong>Score:</strong> {result.result}</p>
          <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%</p>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 max-h-96 overflow-y-auto">
          {displayFeatures.map((featureName) => (
            <div key={featureName}>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {featureName.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <input
                type="number"
                step="any"
                value={features[featureName] || ''}
                onChange={(e) => handleFeatureChange(featureName, e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder={featureDescriptions[featureName] || "Enter value"}
                title={featureDescriptions[featureName]}
              />
            </div>
          ))}
        </div>

        <button
          type="submit"
          disabled={loading || !patientId}
          className="w-full bg-blue-500 text-white py-2 px-4 rounded-md hover:bg-blue-600 disabled:bg-gray-400"
        >
          {loading ? 'Processing...' : 'Make Prediction'}
        </button>
      </form>

      <div className="mt-4 text-sm text-gray-600">
        <p><strong>Note:</strong> Enter the extracted features from fundus image analysis and patient data.</p>
        <p>Leave fields empty for default values (0). Hover over fields for descriptions.</p>
        <p><strong>Expected features:</strong> {displayFeatures.length}</p>
      </div>
    </div>
  );
};

export default FeaturePrediction;