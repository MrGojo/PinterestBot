import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import axios from 'axios';

const FileUpload = ({ onPinsGenerated, onError, onLoading }) => {
  const [isUploading, setIsUploading] = useState(false);

  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      handleFileUpload(acceptedFiles[0]);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'application/vnd.ms-excel': ['.xls'],
      'text/csv': ['.csv']
    },
    multiple: false
  });

  const handleFileUpload = async (file) => {
    setIsUploading(true);
    onLoading(true);
    onError(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post('/api/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      if (response.data.success) {
        onPinsGenerated(response.data.pins);
      } else {
        onError(response.data.error || 'Failed to process file');
      }
    } catch (error) {
      console.error('Upload error:', error);
      if (error.response && error.response.data && error.response.data.error) {
        onError(error.response.data.error);
      } else {
        onError('Failed to upload file. Please try again.');
      }
    } finally {
      setIsUploading(false);
      onLoading(false);
    }
  };

  const handleManualUpload = (event) => {
    const file = event.target.files[0];
    if (file) {
      handleFileUpload(file);
    }
  };

  return (
    <div className="upload-container">
      <div
        {...getRootProps()}
        className={`upload-area ${isDragActive ? 'drag-active' : ''}`}
      >
        <input {...getInputProps()} />
        <div className="upload-icon">📁</div>
        <div className="upload-text">
          <h3>
            {isDragActive
              ? 'Drop your file here...'
              : 'Drag & drop your Excel file here'}
          </h3>
          <p>or click to select a file</p>
          <button className="upload-btn" type="button">
            Choose File
          </button>
        </div>
      </div>

      <input
        type="file"
        className="file-input"
        accept=".xlsx,.xls,.csv"
        onChange={handleManualUpload}
        disabled={isUploading}
      />

      <div className="instructions">
        <h3>📋 Excel File Format Requirements</h3>
        <ul>
          <li>Your Excel file must contain these columns: <strong>title</strong>, <strong>keywords</strong>, <strong>metadata</strong>, <strong>link</strong></li>
          <li>Each row will generate one Pinterest pin</li>
          <li>Title will be displayed on the pin image</li>
          <li>Keywords will be used for file naming</li>
          <li>Metadata will be stored for future Pinterest posting</li>
          <li>Link is the destination URL for the pin</li>
        </ul>
      </div>

      {isUploading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Processing your file...</p>
        </div>
      )}
    </div>
  );
};

export default FileUpload;
