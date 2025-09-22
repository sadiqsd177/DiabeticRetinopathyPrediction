import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import API from "../api";

export default function PatientDetail() {
  const { id } = useParams();
  const [predictions, setPredictions] = useState([]);
  const [features, setFeatures] = useState("");

  useEffect(() => {
    fetchPredictions();
  }, []);

  const fetchPredictions = async () => {
    try {
      const res = await API.get(`/predictions/patient/${id}/`);
      setPredictions(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handlePredict = async (e) => {
    e.preventDefault();
    try {
      const res = await API.post("/predictions/predict/", {
        patient_id: id,
        features: features.split(",").map(Number),
      });
      alert("Prediction: " + res.data.severity);
      fetchPredictions();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Patient Details</h2>

      <h3>Prediction History</h3>
      <ul>
        {predictions.map((p) => (
          <li key={p.id}>
            {p.severity} - {new Date(p.created_at).toLocaleString()}
          </li>
        ))}
      </ul>

      <h3>New Prediction</h3>
      <form onSubmit={handlePredict}>
        <textarea
          placeholder="Enter features (comma separated)"
          value={features}
          onChange={(e) => setFeatures(e.target.value)}
        />
        <button type="submit">Predict</button>
      </form>
    </div>
  );
}
