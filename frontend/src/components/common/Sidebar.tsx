import { Link } from "react-router-dom"

export default function Sidebar() {
  return (
    <aside className="bg-white shadow-sm border-r border-gray-200 min-h-screen flex flex-col">
      <div className="px-6 py-4 border-b border-gray-200">
        <h2 className="text-xl font-bold text-gray-900">
          SupportMind
        </h2>
      </div>

      <nav className="flex-1 px-6">
        <ul className="space-y-2 px-2">
          <li>
            <Link
              to="/dashboard"
              className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                window.location.pathname === "/dashboard"
                  ? "bg-blue-50 text-blue-600"
                  : "text-gray-600 hover:bg-gray-50 hover:text-blue-600"
              `}
            >
              Dashboard
            </Link>
          </li>
          <li>
            <Link
              to="/chat"
              className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                window.location.pathname === "/chat"
                  ? "bg-blue-50 text-blue-600"
                  : "text-gray-600 hover:bg-gray-50 hover:text-blue-600"
              `}
            >
              Chat
            </Link>
          </li>
          <li>
            <Link
              to="/customers"
              className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                window.location.pathname === "/customers"
                  ? "bg-blue-50 text-blue-600"
                  : "text-gray-600 hover:bg-gray-50 hover:text-blue-600"
              `}
            >
              Customers
            </Link>
          </li>
          <li>
            <Link
              to="/memory"
              className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                window.location.pathname === "/memory"
                  ? "bg-blue-50 text-blue-600"
                  : "text-gray-600 hover:bg-gray-50 hover:text-blue-600"
              `}
            >
              Memory
            </Link>
          </li>
          <li>
            <Link
              to="/knowledge-base"
              className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                window.location.pathname === "/knowledge-base"
                  ? "bg-blue-50 text-blue-600"
                  : "text-gray-600 hover:bg-gray-50 hover:text-blue-600"
              `}
            >
              Knowledge Base
            </Link>
          </li>
        </ul>
      </nav>

      <div className="px-6 py-4 border-t border-gray-200">
        <p className="text-xs text-gray-500">
          Version 0.1.0
        </p>
      </div>
    </aside>
  )
}