import React, { useState } from 'react';
import axios from 'axios';
import { ArrowRight, Loader2, Type, Wand2, CheckCircle, AlertCircle } from 'lucide-react';
import FileUpload from './components/FileUpload';
import './App.css';

function App() {
  const [sourceFile, setSourceFile] = useState(null);
  const [targetFile, setTargetFile] = useState(null);
  const [fontName, setFontName] = useState('Times New Roman');
  const [fontSize, setFontSize] = useState(12);
  const [isProcessing, setIsProcessing] = useState(false);
  const [toast, setToast] = useState(null);

  const showToast = (type, message) => {
    setToast({ type, message });
    setTimeout(() => setToast(null), 5000);
  };

  const handleProcess = async () => {
    if (!sourceFile || !targetFile) {
      showToast('error', 'Please upload both source and target files.');
      return;
    }

    setIsProcessing(true);

    const formData = new FormData();
    formData.append('sourceFile', sourceFile);
    formData.append('targetFile', targetFile);
    formData.append('fontName', fontName);
    formData.append('fontSize', fontSize);

    try {
      // Use relative URL for API - works both locally and in Docker
      const response = await axios.post('/api/process', formData, {
        responseType: 'blob',
      });

      // Create download link
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `processed_${sourceFile.name}`);
      document.body.appendChild(link);
      link.click();
      link.remove();

      showToast('success', 'Document processed and downloaded successfully.');
    } catch (err) {
      console.error(err);
      showToast('error', 'An error occurred while processing the documents.');
    } finally {
      setIsProcessing(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="logo-container">
          <div className="logo-icon">
            <Wand2 size={32} />
          </div>
        </div>
        <h1 className="app-title">Word<span>Shift</span></h1>
        <p className="app-subtitle">
          Seamlessly merge content into your templates while preserving headers, footers, and style.
        </p>
      </header>

      <div className="main-card">
        <div className="card-header">
          <h2 className="card-title">Document Configuration</h2>
          <p className="card-description">Upload your files and configure the output settings below.</p>
        </div>

        <div className="card-content">
          <div className="grid-layout">
            <div className="form-group">
              <label className="form-label">Source Document</label>
              <FileUpload
                file={sourceFile}
                setFile={setSourceFile}
              />
            </div>
            <div className="form-group">
              <label className="form-label">Target Template</label>
              <FileUpload
                file={targetFile}
                setFile={setTargetFile}
              />
            </div>
          </div>

          <div className="separator"></div>

          <h3 className="section-title">
            <Type size={16} />
            Typography Settings
          </h3>

          <div className="grid-layout">
            <div className="form-group">
              <label htmlFor="fontName" className="form-label">Font Family</label>
              <input
                id="fontName"
                type="text"
                className="form-input"
                value={fontName}
                onChange={(e) => setFontName(e.target.value)}
                placeholder="e.g. Times New Roman"
              />
            </div>
            <div className="form-group">
              <label htmlFor="fontSize" className="form-label">Font Size</label>
              <input
                id="fontSize"
                type="number"
                className="form-input"
                value={fontSize}
                onChange={(e) => setFontSize(e.target.value)}
                min="8"
                max="72"
              />
            </div>
          </div>
        </div>

        <div className="card-footer">
          <button
            onClick={handleProcess}
            disabled={isProcessing || !sourceFile || !targetFile}
            className="btn-primary"
          >
            {isProcessing ? (
              <>
                <Loader2 className="animate-spin" size={20} />
                Processing Documents...
              </>
            ) : (
              <>
                Process & Download
                <ArrowRight size={20} />
              </>
            )}
          </button>
        </div>
      </div>

      <div className="footer-text">
        <p>WordShift &copy; {new Date().getFullYear()}</p>
      </div>

      {toast && (
        <div className={`toast ${toast.type}`}>
          {toast.type === 'success' ? <CheckCircle size={20} color="var(--success-color)" /> : <AlertCircle size={20} color="var(--error-color)" />}
          <span>{toast.message}</span>
        </div>
      )}
    </div>
  );
}

export default App;
