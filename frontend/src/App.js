// src/App.js
import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Login from "./pages/Login.jsx";
import Signup from "./pages/Signup.jsx";
import DoctorDashboard from "./Doctor/Dashboard";
import PatientDetail from "./Doctor/PatientDetail";
import PatientResults from "./Patient/Results";


function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/doctor" element={<DoctorDashboard />} />
        <Route path="/doctor/dashboard" element={<DoctorDashboard />} />
        <Route path="/patient/dashboard" element={<PatientResults />} />
        <Route path="/patient/:id" element={<PatientDetail />} />
        <Route path="/results" element={<PatientResults />} />
      </Routes>
    </Router>
  );
}

export default App;
