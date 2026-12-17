import { useContext } from "react"
import { useAuth } from "../context/AuthContext"

export const useAuthHook = () => {
  const context = useContext(useAuth())
  if (!context) {
    throw new Error("useAuth must be used within an AuthProvider")
  }
  return context
}