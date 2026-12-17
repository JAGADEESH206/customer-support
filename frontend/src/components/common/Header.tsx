import { useAuth } from "../../context/AuthContext"

export default function Header() {
  const { user, isAuthenticated } = useAuth()

  return (
    <header className="bg-white shadow-sm border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-6 py-3 flex items-center justify-between">
        <h1 className="text-xl font-bold text-gray-900">
          SupportMind AI
        </h1>

        {!isAuthenticated && (
          <div className="flex items-center gap-3">
            <a href="/login" className="text-blue-600 hover:text-blue-800 text-sm font-medium">
              Login
            </a>
            <a href="/register" className="text-blue-600 hover:text-blue-800 text-sm font-medium">
              Register
            </a>
          </div>
        )}

        {isAuthenticated && (
          <div className="flex items-center gap-3">
            <span className="text-gray-600 font-medium">
              {user?.name || "User"}
            </span>
            <button
              onClick={() => console.log("Profile clicked")}
              className="hidden sm:flex items-center px-3 py-2 text-sm font-medium text-gray-600 hover:text-gray-800 rounded-md transition-colors"
            >
              Profile
            </button>
          </div>
        )}
      </div>
    </header>
  )
}