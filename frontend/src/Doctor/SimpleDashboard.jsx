import React from 'react';

const SimpleDashboard = () => {
  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user_type');
    window.location.href = '/';
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        backgroundColor: '#f8f9fa',
        padding: '15px',
        marginBottom: '20px',
        borderRadius: '5px'
      }}>
        <h1 style={{ margin: 0, color: '#333' }}>Doctor Dashboard</h1>
        <button 
          onClick={handleLogout}
          style={{
            backgroundColor: '#dc3545',
            color: 'white',
            border: 'none',
            padding: '8px 16px',
            borderRadius: '4px',
            cursor: 'pointer'
          }}
        >
          Logout
        </button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
        <div style={{ 
          backgroundColor: 'white', 
          padding: '20px', 
          borderRadius: '8px',
          boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
        }}>
          <h2 style={{ marginTop: 0 }}>My Patients</h2>
          <div style={{ border: '1px solid #ddd', borderRadius: '4px' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse' }}>
              <thead>
                <tr style={{ backgroundColor: '#f8f9fa' }}>
                  <th style={{ padding: '12px', textAlign: 'left', borderBottom: '1px solid #ddd' }}>Name</th>
                  <th style={{ padding: '12px', textAlign: 'left', borderBottom: '1px solid #ddd' }}>Email</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td style={{ padding: '12px', borderBottom: '1px solid #eee' }}>Alice Johnson</td>
                  <td style={{ padding: '12px', borderBottom: '1px solid #eee' }}>patient1@test.com</td>
                </tr>
                <tr>
                  <td style={{ padding: '12px', borderBottom: '1px solid #eee' }}>Bob Wilson</td>
                  <td style={{ padding: '12px', borderBottom: '1px solid #eee' }}>patient2@test.com</td>
                </tr>
                <tr>
                  <td style={{ padding: '12px' }}>Carol Davis</td>
                  <td style={{ padding: '12px' }}>patient3@test.com</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <div style={{ 
          backgroundColor: 'white', 
          padding: '20px', 
          borderRadius: '8px',
          boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
        }}>
          <h2 style={{ marginTop: 0 }}>Recent Predictions</h2>
          <div style={{ color: '#666', textAlign: 'center', padding: '40px 0' }}>
            No predictions yet. Patients will appear here after making predictions.
          </div>
        </div>
      </div>

      <div style={{ 
        marginTop: '30px', 
        padding: '20px', 
        backgroundColor: '#e7f3ff', 
        borderRadius: '8px',
        border: '1px solid #b3d9ff'
      }}>
        <h3 style={{ marginTop: 0, color: '#0066cc' }}>Welcome to the Doctor Dashboard!</h3>
        <p style={{ margin: '10px 0', color: '#333' }}>
          This is a simplified version of the dashboard. You can:
        </p>
        <ul style={{ color: '#333', paddingLeft: '20px' }}>
          <li>View your patients</li>
          <li>Monitor recent predictions</li>
          <li>Access patient details and history</li>
        </ul>
        <p style={{ margin: '10px 0 0 0', color: '#666', fontSize: '14px' }}>
          <strong>Login Credentials:</strong> doctor@test.com / doctor123
        </p>
      </div>
    </div>
  );
};

export default SimpleDashboard;