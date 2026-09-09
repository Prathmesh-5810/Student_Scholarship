import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api'

export const frivenAPI = {
  // Session management
  createSession: async () => {
    const response = await axios.post(`${API_BASE_URL}/session/new`)
    return response.data
  },

  getSession: async (sessionId: string) => {
    const response = await axios.get(`${API_BASE_URL}/session/${sessionId}`)
    return response.data
  },

  deleteSession: async (sessionId: string) => {
    const response = await axios.delete(`${API_BASE_URL}/session/${sessionId}`)
    return response.data
  },

  // Chat with FRIYEN
  chat: async (sessionId: string, message: string, conversationHistory: any[] = []) => {
    const response = await axios.post(`${API_BASE_URL}/chat`, {
      message,
      session_id: sessionId,
      conversation_history: conversationHistory,
    })
    return response.data
  },

  // Health check
  healthCheck: async () => {
    const response = await axios.get(`${API_BASE_URL}/health`)
    return response.data
  },
}
