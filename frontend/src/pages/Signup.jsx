import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";
import './AuthForm.css';
import './Signup.css';

const Signup = () => {
  const [form, setForm] = useState({
    email: "",
    password: "",
    confirmPassword: "",
    name: "",
    userType: "doctor",
    dob: "",
    doctor: ""
  });
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    if (form.password !== form.confirmPassword) {
      setError("Passwords do not match");
      return;
    }
    try {
      let payload = {
        email: form.email,
        password: form.password,
        name: form.name
      };
      let url = "/api/app/signup/doctor/";
      if (form.userType === "patient") {
        url = "/api/app/signup/patient/";
        payload = { ...payload, dob: form.dob, doctor: form.doctor };
      }
      await API.post(url, payload);
      setSuccess("Registration successful! Redirecting to login...");
      setTimeout(() => navigate("/"), 1500);
    } catch (err) {
      setError(
        err.response?.data?.error || "Registration failed. Please try again."
      );
    }
  };

  return (
    <div className="signup-container">
      <div className="signup-form">
        <h2 className="signup-title">
          Create Account
        </h2>
        <form className="form" onSubmit={handleSubmit}>
          <div className="user-type-selection">
            <label className="radio-label">
              <input
                type="radio"
                name="userType"
                value="doctor"
                checked={form.userType === "doctor"}
                onChange={handleChange}
                className="radio-input"
              />
              Doctor
            </label>
            <label className="radio-label">
              <input
                type="radio"
                name="userType"
                value="patient"
                checked={form.userType === "patient"}
                onChange={handleChange}
                className="radio-input"
              />
              Patient
            </label>
          </div>
          <div className="form-group">
            <label className="label">Name</label>
            <input
              type="text"
              name="name"
              value={form.name}
              onChange={handleChange}
              placeholder="Enter your name"
              className="input-field"
              required
            />
          </div>
          <div className="form-group">
            <label className="label">Email</label>
            <input
              type="email"
              name="email"
              value={form.email}
              onChange={handleChange}
              placeholder="Enter your email"
              className="input-field"
              required
            />
          </div>
          <div className="form-group">
            <label className="label">Password</label>
            <input
              type="password"
              name="password"
              value={form.password}
              onChange={handleChange}
              placeholder="Create a password"
              className="input-field"
              required
            />
          </div>
          <div className="form-group">
            <label className="label">Confirm Password</label>
            <input
              type="password"
              name="confirmPassword"
              value={form.confirmPassword}
              onChange={handleChange}
              placeholder="Confirm your password"
              className="input-field"
              required
            />
          </div>
          {form.userType === "patient" && (
            <>
              <div className="form-group">
                <label className="label">Date of Birth</label>
                <input
                  type="date"
                  name="dob"
                  value={form.dob}
                  onChange={handleChange}
                  className="input-field"
                />
              </div>
              <div className="form-group">
                <label className="label">Doctor ID (optional)</label>
                <input
                  type="text"
                  name="doctor"
                  value={form.doctor}
                  onChange={handleChange}
                  placeholder="Enter your doctor's ID"
                  className="input-field"
                />
              </div>
            </>
          )}
          {error && <div className="error-message">{error}</div>}
          {success && <div className="success-message">{success}</div>}
          <button
            type="submit"
            className="signup-button"
          >
            Sign Up
          </button>
        </form>
        <p className="login-link">
          Already have an account?{" "}
          <a href="/" className="link">
            Login
          </a>
        </p>
      </div>
    </div>
  );
};

export default Signup;