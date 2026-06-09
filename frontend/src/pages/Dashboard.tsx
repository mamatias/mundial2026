import { useAuth } from '../context/AuthContext'
import { useNavigate } from 'react-router-dom'

export default function Dashboard() {
  const { logout } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {
    logout()
    navigate('/login')
  }

  return (
    <div className="dashboard">
      <nav className="navbar">
        <h1>Mundial 2026 - Pronósticos</h1>
        <div className="nav-actions">
          <button onClick={() => navigate('/change-password')}>
            Cambiar Contraseña
          </button>
          <button className="btn-logout" onClick={handleLogout}>
            Cerrar Sesión
          </button>
        </div>
      </nav>
      <main className="dashboard-content">
        <h2>Bienvenido</h2>
        <p>Has iniciado sesión correctamente.</p>
      </main>
    </div>
  )
}
