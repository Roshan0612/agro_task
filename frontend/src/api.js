import axios from 'axios'

const API_BASE_URL = '/api'

export const api = {
  // Upload ZIP file
  uploadZip: async (file) => {
    const formData = new FormData()
    formData.append('file', file)

    const response = await axios.post(`${API_BASE_URL}/upload/zip`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    return response.data
  },

  // Upload GitHub repository
  uploadGithub: async (repoUrl) => {
    const response = await axios.post(`${API_BASE_URL}/upload/github`, {
      repo_url: repoUrl,
    })
    return response.data
  },

  // Query codebase
  queryCodebase: async (question, codebaseId = null) => {
    const response = await axios.post(`${API_BASE_URL}/query`, {
      question,
      codebase_id: codebaseId,
    })
    return response.data
  },

  // Get history
  getHistory: async (limit = 10) => {
    const response = await axios.get(`${API_BASE_URL}/history`, {
      params: { limit },
    })
    return response.data
  },

  // Clear history
  clearHistory: async () => {
    const response = await axios.delete(`${API_BASE_URL}/history`)
    return response.data
  },

  // Get system status
  getStatus: async () => {
    const response = await axios.get(`${API_BASE_URL}/status`)
    return response.data
  },
}
