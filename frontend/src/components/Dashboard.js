import React, { useEffect, useState } from "react";
import API from "../api/api";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const [patients, setPatients] = useState([]);
  const [newPatient, setNewPatient] = useState({ name: "", dob: "" });
  const navigate = useNavigate();

  useEffect(() => {
    fetchPatients();
  }, []);

  const fetchPatients = async () => {
    try {
      const res = await API.get("/patients/");
      setPatients(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleAddPatient = async (e) => {
    e.preventDefault();
    try {
      await API.post("/patients/", newPatient);
      setNewPatient({ name: "", dob: "" });
      fetchPatients();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Doctor Dashboard</h2>

      {/* Patient List */}
      <h3>Patients</h3>
      <ul>
        {patients.map((p) => (
        <li key={p.id}>
            {p.name} (DOB: {p.dob}){" "}
            <button onClick={() => navigate(`/patient/${p.id}`)}>
              View
            </button>
          </li>
        ))}
      </ul>

      {/* Add Patient Form */}
      <h3>Add Patient</h3>
      <form onSubmit={handleAddPatient}>
        <input
          type="text"
          placeholder="Name"
          value={newPatient.name}
          onChange={(e) => setNewPatient({ ...newPatient, name: e.target.value })}
          required
        />
        <input
          type="text"
          placeholder="DOB"
          value={newPatient.dob}
          onChange={(e) => setNewPatient({ ...newPatient, dob: e.target.value })}
          required
        />
        <button type="submit">Add</button>
      </form>
    </div>
  );
}

