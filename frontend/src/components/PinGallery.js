import React from 'react';
import axios from 'axios';

const PinGallery = ({ pins }) => {
  const handleDownload = async (filename) => {
    try {
      const response = await axios.get(`/api/download/${filename}`, {
        responseType: 'blob',
      });

      // Create blob link to download
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', filename);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error('Download error:', error);
      alert('Failed to download file. Please try again.');
    }
  };

  const getImagePreview = (imagePath) => {
    // For now, we'll use a placeholder since we're generating images server-side
    // In a real implementation, you'd serve the images via a static endpoint
    return `data:image/svg+xml;base64,${btoa(`
      <svg width="300" height="450" xmlns="http://www.w3.org/2000/svg">
        <rect width="300" height="450" fill="#FF6B6B"/>
        <text x="150" y="225" font-family="Arial, sans-serif" font-size="20" fill="white" text-anchor="middle" dominant-baseline="middle">
          Pin Preview
        </text>
      </svg>
    `)}`;
  };

  return (
    <div className="pin-gallery">
      <div className="gallery-header">
        <h2>🎨 Generated Pins</h2>
        <p>Your {pins.length} pins are ready for download!</p>
      </div>

      <div className="gallery-grid">
        {pins.map((pin, index) => (
          <div key={index} className="pin-card">
            <img
              src={getImagePreview(pin.image_path)}
              alt={`Pin: ${pin.title}`}
              className="pin-image"
            />
            <div className="pin-info">
              <h3 className="pin-title">{pin.title}</h3>
              <div className="pin-meta">
                <p><strong>Keywords:</strong> {pin.keywords}</p>
                <p><strong>Link:</strong> {pin.link.length > 50 ? pin.link.substring(0, 50) + '...' : pin.link}</p>
              </div>
              <button
                className="download-btn"
                onClick={() => handleDownload(pin.filename)}
              >
                📥 Download Pin
              </button>
            </div>
          </div>
        ))}
      </div>

      <div className="gallery-footer">
        <p style={{ textAlign: 'center', color: 'white', marginTop: '2rem' }}>
          💡 <strong>Next Steps:</strong> Download your pins and upload them to Pinterest with the provided links!
        </p>
      </div>
    </div>
  );
};

export default PinGallery;
