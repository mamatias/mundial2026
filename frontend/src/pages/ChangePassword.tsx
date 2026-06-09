import { useState, type FormEvent } from 'react'
import { useNavigate } from 'react-router-dom'
import { changePassword as apiChangePassword } from '../api/auth'

export default function ChangePassword() {
  const [current, setCurrent] = useState('')
  const [newPass, setNewPass] = useState('')
  const [error, setError] = useState('')
  const [success, setSuccess] = useState(false)
  const navigate = useNavigate()

  async function handleSubmit(e: FormEvent) {
    e.preventDefault()
    setError('')
    setSuccess(false)
    try {
      await apiChangePassword({
        current_password: current,
        new_password: newPass,
      })
      setSuccess(true)
      setCurrent('')
      setNewPass('')
    } catch {
      setError('La contraseña actual es incorrecta')
    }
  }

  return (
    <div className="change-password-container">
      <form className="change-password-form" onSubmit={handleSubmit}>
        <h2>Cambiar Contraseña</h2>
        {error && <p className="error">{error}</p>}
        {success && <p className="success">Contraseña actualizada correctamente</p>}
        <input
          type="password"
          placeholder="Contraseña actual"
          value={current}
          onChange={(e) => setCurrent(e.target.value)}
          required
        />
        <input
          type="password"
          placeholder="Nueva contraseña (mín. 8 caracteres)"
          value={newPass}
          onChange={(e) => setNewPass(e.target.value)}
          required
          minLength={8}
        />
        <div className="form-actions">
          <button type="submit">Actualizar</button>
          <button type="button" className="btn-secondary" onClick={() => navigate('/')}>
            Cancelar
          </button>
        </div>
      </form>
    </div>
  )
}
