import { useNavigate } from "react-router-dom"
import { useAuth } from "../../context/AuthContext"
import Link from "next/link"

export default function Navbar() {
  const { user, isAuthenticated, logout } = useAuth()
  const navigate = useNavigate()

  return (
    <nav className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-10">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <Link to="/" className="text-xl font-bold text-blue-60">
            SupportMind
          </Link>
        </div>

        <div className="hidden md:flex items-center gap-6">
          {!isAuthenticated && (
            <>
              <Link to="/login" className="text-gray-600 hover:text-blue-600 transition-colors">
                Login
              </Link>
              <Link to="/register" className="text-gray-600 hover:text-blue-600 transition-colors">
                Register
              </Link>
            </>
          )}

          {isAuthenticated && (
            <>
              <span className="text-gray-600 font-medium">
                {user?.name || "User"}
              </span>
              <button
                onClick={logout}
                className="hidden sm:flex items-center px-4 py-2 text-sm font-medium text-red-600 hover:text-red-800"
              >
                Logout
              </button>
            </>
          )}
        </div>
      </div>
    </nav>
  )
}