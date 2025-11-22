import React, { useCallback, useId } from 'react';
import { Upload, FileText, X } from 'lucide-react';

const FileUpload = ({ file, setFile, accept = ".docx" }) => {
    const handleDrop = useCallback((e) => {
        e.preventDefault();
        e.stopPropagation();

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            setFile(e.dataTransfer.files[0]);
        }
    }, [setFile]);

    const handleChange = (e) => {
        if (e.target.files && e.target.files[0]) {
            setFile(e.target.files[0]);
        }
    };

    const handleDragOver = (e) => {
        e.preventDefault();
        e.stopPropagation();
    };

    const inputId = useId();

    return (
        <div className="file-upload-container">
            {!file ? (
                <div
                    onDrop={handleDrop}
                    onDragOver={handleDragOver}
                    className="dropzone"
                    onClick={() => document.getElementById(inputId).click()}
                >
                    <input
                        type="file"
                        id={inputId}
                        accept={accept}
                        onChange={handleChange}
                        style={{ display: 'none' }}
                    />
                    <div className="upload-icon-wrapper">
                        <Upload size={24} />
                    </div>
                    <p className="upload-text">Click or drag file</p>
                    <p className="upload-hint">DOCX up to 10MB</p>
                </div>
            ) : (
                <div className="file-info">
                    <div className="file-details">
                        <div className="file-icon-wrapper">
                            <FileText size={20} />
                        </div>
                        <div>
                            <p className="file-name">{file.name}</p>
                            <p className="file-size">{(file.size / 1024).toFixed(1)} KB</p>
                        </div>
                    </div>
                    <button
                        onClick={(e) => {
                            e.stopPropagation();
                            setFile(null);
                        }}
                        className="remove-btn"
                        title="Remove file"
                    >
                        <X size={16} />
                    </button>
                </div>
            )}
        </div>
    );
};

export default FileUpload;
