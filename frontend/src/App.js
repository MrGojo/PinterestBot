import React, { useState } from 'react';
import './App.css';
import FileUpload from './components/FileUpload';
import PinGallery from './components/PinGallery';
import Header from './components/Header';
import CanvaIntegration from './components/CanvaIntegration';

function App() {
  const [generatedPins, setGeneratedPins] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [canvaStatus, setCanvaStatus] = useState({ connected: false, has_credentials: false });

  const handlePinsGenerated = (pins) => {
    setGeneratedPins(pins);
    setError(null);
  };

  const handleError = (errorMessage) => {
    setError(errorMessage);
    setGeneratedPins([]);
  };

  const handleLoading = (loading) => {
    setIsLoading(loading);
  };

  return (
    <div className="App">
      <Header />
      <main className="main-content">
        <div className="container">
          <div className="welcome-section">
            <h1>Pinterest Pin Generator</h1>
            <p>Upload your Excel file with pin data and generate beautiful Pinterest pins automatically!</p>
            <div className="features">
              <div className="feature">
                <span className="feature-icon">📊</span>
                <span>Excel/CSV Upload</span>
              </div>
              <div className="feature">
                <span className="feature-icon">🎨</span>
                <span>Custom Styling</span>
              </div>
              <div className="feature">
                <span className="feature-icon">📱</span>
                <span>Pinterest Ready</span>
              </div>
              <div className="feature">
                <span className="feature-icon">💾</span>
                <span>Download Pins</span>
              </div>
            </div>
          </div>

          <CanvaIntegration onStatusChange={setCanvaStatus} />

          <FileUpload 
            onPinsGenerated={handlePinsGenerated}
            onError={handleError}
            onLoading={handleLoading}
          />

          {error && (
            <div className="error-message">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}

          {isLoading && (
            <div className="loading">
              <div className="spinner"></div>
              <p>Generating your pins...</p>
            </div>
          )}

          {generatedPins.length > 0 && (
            <PinGallery pins={generatedPins} />
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
