import React, { useState, useEffect } from 'react';
import axios from 'axios';

const CanvaIntegration = ({ onStatusChange }) => {
  const [canvaStatus, setCanvaStatus] = useState({ connected: false, has_credentials: false });
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    checkCanvaStatus();
  }, []);

  const checkCanvaStatus = async () => {
    try {
      const response = await axios.get('/api/canva/status');
      setCanvaStatus(response.data);
      if (onStatusChange) {
        onStatusChange(response.data);
      }
    } catch (error) {
      console.error('Failed to check Canva status:', error);
    }
  };

  const connectCanva = async () => {
    setIsLoading(true);
    try {
      const response = await axios.get('/api/canva/auth');
      window.location.href = response.data.auth_url;
    } catch (error) {
      console.error('Failed to initiate Canva auth:', error);
      alert('Failed to connect to Canva. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const disconnectCanva = async () => {
    try {
      await axios.post('/api/canva/disconnect');
      setCanvaStatus({ connected: false, has_credentials: canvaStatus.has_credentials });
      if (onStatusChange) {
        onStatusChange({ connected: false, has_credentials: canvaStatus.has_credentials });
      }
      alert('Disconnected from Canva successfully!');
    } catch (error) {
      console.error('Failed to disconnect from Canva:', error);
      alert('Failed to disconnect from Canva. Please try again.');
    }
  };

  // Check for Canva connection success in URL params
  useEffect(() => {
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('canva_connected') === 'true') {
      checkCanvaStatus();
      // Clean up URL
      window.history.replaceState({}, document.title, window.location.pathname);
    }
  }, []);

  if (!canvaStatus.has_credentials) {
    return (
      <div className="canva-integration">
        <div className="canva-card">
          <div className="canva-icon">🎨</div>
          <h3>Canva Integration</h3>
          <p>To use Canva API for enhanced pin generation, you need to configure your Canva API credentials.</p>
          <div className="setup-instructions">
            <h4>Setup Instructions:</h4>
            <ol>
              <li>Create a <a href="https://www.canva.com/developers/" target="_blank" rel="noopener noreferrer">Canva Developer account</a></li>
              <li>Create a new integration and get your Client ID and Secret</li>
              <li>Copy <code>env.example</code> to <code>.env</code> in the backend folder</li>
              <li>Add your Canva credentials to the <code>.env</code> file</li>
              <li>Restart the backend server</li>
            </ol>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="canva-integration">
      <div className="canva-card">
        <div className="canva-icon">🎨</div>
        <h3>Canva Integration</h3>
        
        {canvaStatus.connected ? (
          <div className="connected-state">
            <div className="status-indicator connected">
              <span className="status-dot"></span>
              Connected to Canva
            </div>
            <p>You're connected to Canva! Your pins will be generated using Canva's design API.</p>
            <button 
              className="disconnect-btn"
              onClick={disconnectCanva}
            >
              Disconnect from Canva
            </button>
          </div>
        ) : (
          <div className="disconnected-state">
            <div className="status-indicator disconnected">
              <span className="status-dot"></span>
              Not Connected
            </div>
            <p>Connect to Canva for enhanced pin generation with professional design templates.</p>
            <button 
              className="connect-btn"
              onClick={connectCanva}
              disabled={isLoading}
            >
              {isLoading ? 'Connecting...' : 'Connect to Canva'}
            </button>
          </div>
        )}
        
        <div className="benefits">
          <h4>Canva Benefits:</h4>
          <ul>
            <li>🎨 Professional design templates</li>
            <li>✨ High-quality fonts and styling</li>
            <li>🚀 Faster image generation</li>
            <li>📱 Pinterest-optimized dimensions</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default CanvaIntegration;
