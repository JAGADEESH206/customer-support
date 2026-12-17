import { Navigate } from "react-router-dom"
import { AuthContext } from "./context/AuthContext"
import axios from "./services/api"

function App() {
  return (
    <AuthContext>
      <Navigate to="/" />
    </AuthContext>
  )
}

export default App