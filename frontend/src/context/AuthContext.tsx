import { createContext, useContext, useState, useEffect } from "react"

type UserRole = "customer" | "agent" | "admin"

interface User {
  id: string
  name: string
  email: string
  role: UserRole
  avatar_url?: string
}

interface AuthContextProps {
  user: User | null
  token: string | null
  isAuthenticated: boolean
  login: (email: string, password: string) => Promise<void>
  register: (userData: {
    name: string
    email: string
    password: string
    phone?: string
    company?: string
  }) => Promise<void>
  logout: () => void
  checkAuth: () => Promise<void>
}

const AuthContext = createContext<AuthContextProps | undefined>(undefined)

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider")
  }
  return context
}

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
  const [user, setUser] = useState<User | null>(null)
  const [token, setToken] = useState<string | null>(null)
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(false)
  const [loading, setLoading] = useState<boolean>(true)

  // Check auth status on mount
  useEffect(() => {
    const checkAuthStatus = async () => {
      try {
        // Try to get session from localStorage
        const storedToken = localStorage.getItem("supportmind_token")
        const storedUser = localStorage.getItem("supportmind_user")

        if (storedToken && storedUser) {
          setToken(storedToken)
          setUser(JSON.parse(storedUser))
          setIsAuthenticated(true)
        }
      } catch (error) {
        console.error("Auth check failed:", error)
      } finally {
        setLoading(false)
      }
    }

    checkAuthStatus()
  }, [])

  // Login
  const login = async (email: string, password: string) => {
    try {
      const response = await fetch("http://localhost:8000/api/v1/auth/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email, password }),
        credentials: "include",
      })

      if (!response.ok) {
        const error = await response.json()
        throw new Error(error.detail || "Login failed")
      }

      const data = await response.json()
      setToken(data.access_token)
      setIsAuthenticated(true)

      // Fetch user data
      const userResponse = await fetch(
        "http://localhost:8000/api/v1/auth/me",
        {
          headers: {
            "Authorization": `Bearer ${data.access_token}`,
          },
          credentials: "include",
        }
      )
      const userData = await userResponse.json()
      setUser(userData)

      // Store in localStorage
      localStorage.setItem("supportmind_token", data.access_token)
      localStorage.setItem("supportmind_user", JSON.stringify(userData))
    } catch (error: any) {
      console.error("Login error:", error)
      throw error
    }
  }

  // Register
  const register = async (userData: {
    name: string
    email: string
    password: string
    phone?: string
    company?: string
  }) => {
    try {
      const response = await fetch("http://localhost:8000/api/v1/auth/register", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(userData),
        credentials: "include",
      })

      if (!response.ok) {
        const error = await response.json()
        throw new Error(error.detail || "Registration failed")
      }

      const data = await response.json()
      await login(userData.email, userData.password)
    } catch (error: any) {
      console.error("Registration error:", error)
      throw error
    }
  }

  // Logout
  const logout = () => {
    setToken(null)
    setUser(null)
    setIsAuthenticated(false)
    localStorage.removeItem("supportmind_token")
    localStorage.removeItem("supportmind_user")
  }

  // Check auth - just re-validate session
  const checkAuth = async () => {
    if (!token) {
      setIsAuthenticated(false)
      return
    }
    try {
      const response = await fetch(
        "http://localhost:8000/api/v1/auth/me",
        {
          headers: {
            "Authorization": `Bearer ${token}`,
          },
          credentials: "include",
        }
      )
      if (!response.ok) {
        logout()
      } else {
        const userData = await response.json()
        setUser(userData)
        setIsAuthenticated(true)
      }
    } catch (error) {
      logout()
    }
  }

  return (
    <AuthContext.Provider value={{ user, token, isAuthenticated, login, register, logout, checkAuth, loading }}>
      {children}
    </AuthContext.Provider>
  )
}