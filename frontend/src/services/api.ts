import axios from "axios"

export const api = axios.create({
  baseURL: "http://localhost:8000/api/v1",
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
})

// Auth interceptor - add token automatically
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("supportmind_token")
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

export default api