import React, { useState } from 'react'
import { api } from '../api'

function UploadSection({ onSuccess, onError }) {
  const [selectedFile, setSelectedFile] = useState(null)
  const [githubUrl, setGithubUrl] = useState('')
  const [uploading, setUploading] = useState(false)

  const handleFileChange = (e) => {
    const file = e.target.files[0]
    if (file) {
      if (!file.name.endsWith('.zip')) {
        onError(new Error('Only ZIP files are supported'))
        return
      }
      setSelectedFile(file)
    }
  }

  const handleZipUpload = async () => {
    if (!selectedFile) {
      onError(new Error('Please select a ZIP file'))
      return
    }

    setUploading(true)
    try {
      const result = await api.uploadZip(selectedFile)
      onSuccess(result)
      setSelectedFile(null)
    } catch (err) {
      onError(err.response?.data?.detail ? new Error(err.response.data.detail) : err)
    } finally {
      setUploading(false)
    }
  }

  const handleGithubUpload = async () => {
    if (!githubUrl.trim()) {
      onError(new Error('Please enter a GitHub URL'))
      return
    }

    if (!githubUrl.match(/^https:\/\/github\.com\/[\w\-]+\/[\w\-\.]+$/)) {
      onError(new Error('Invalid GitHub URL format. Use: https://github.com/owner/repo'))
      return
    }

    setUploading(true)
    try {
      const result = await api.uploadGithub(githubUrl)
      onSuccess(result)
      setGithubUrl('')
    } catch (err) {
      onError(err.response?.data?.detail ? new Error(err.response.data.detail) : err)
    } finally {
      setUploading(false)
    }
  }

  return (
    <section className="upload-section">
      <h2>Upload Codebase</h2>
      
      <div className="upload-options">
        {/* ZIP Upload */}
        <div className="upload-option">
          <h3>Upload ZIP File</h3>
          
          <div className="file-input-wrapper">
            <label htmlFor="file-input" className="file-input-label">
              Choose ZIP File
            </label>
            <input
              id="file-input"
              type="file"
              accept=".zip"
              onChange={handleFileChange}
              className="file-input"
              disabled={uploading}
            />
          </div>
          
          {selectedFile && (
            <div className="file-name">
              Selected: {selectedFile.name}
            </div>
          )}
          
          <button
            onClick={handleZipUpload}
            disabled={!selectedFile || uploading}
            className="btn"
          >
            {uploading ? 'Processing...' : 'Upload ZIP'}
          </button>
        </div>

        {/* GitHub Upload */}
        <div className="upload-option">
          <h3>GitHub Repository URL</h3>
          
          <input
            type="text"
            placeholder="https://github.com/owner/repo"
            value={githubUrl}
            onChange={(e) => setGithubUrl(e.target.value)}
            disabled={uploading}
          />
          
          <button
            onClick={handleGithubUpload}
            disabled={!githubUrl.trim() || uploading}
            className="btn"
          >
            {uploading ? 'Cloning...' : 'Clone & Process'}
          </button>
        </div>
      </div>
    </section>
  )
}

export default UploadSection
