import React, { useState } from 'react';
import api from '../api/api';

export default function PredictionForm({ patientId }) {
  const [featuresText, setFeaturesText] = useState('{ "feature1": 0.5, "feature2": 1.2, "feature3": 0.3 }');
  const [result, setResult] = useState(null);

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      const features = JSON.parse(featuresText);
      const response = await api.post('/api/app/predictions/', { patient_id: patientId, features });
      setResult(response.data);
    } catch (err) {
      console.error(err);
      alert('Prediction failed. Check server and model.');
    }
  }

  return (
    <div>
      <h3>Make a Prediction</h3>
      <form onSubmit={handleSubmit}>
        <textarea
          rows={6}
          cols={60}
          value={featuresText}
          onChange={(e) => setFeaturesText(e.target.value)}
        />
        <br />
        <button type="submit">Predict</button>
      </form>
      {result && (
        <pre style={{ background: '#eee', padding: '10px' }}>
          {JSON.stringify(result, null, 2)}
        </pre>
      )}
    </div>
  );
}
