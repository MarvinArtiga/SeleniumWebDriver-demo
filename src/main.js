import './style.css'

const app = document.querySelector('#app')

app.innerHTML = `
  <div class="login-container">
    <h1>Iniciar Sesión</h1>
    <p class="subtitle">Aplicación de prueba para Selenium</p>

    <form id="loginForm">
      <div class="form-group">
        <label for="username">Usuario</label>
        <input 
          type="text" 
          id="username" 
          name="username" 
          placeholder="Ingresa tu usuario"
          autocomplete="username"
          required
        />
      </div>

      <div class="form-group">
        <label for="password">Contraseña</label>
        <div class="password-wrapper">
          <input 
            type="password" 
            id="password" 
            name="password" 
            placeholder="Ingresa tu contraseña"
            autocomplete="current-password"
            required
          />
          <button type="button" class="toggle-password" id="togglePassword" title="Mostrar/Ocultar contraseña">
            👁️
          </button>
        </div>
      </div>

      <button type="submit">Ingresar</button>
    </form>

    <div id="message" class="message"></div>

    <p class="hint">
      Usuario: <strong>admin</strong><br>
      Contraseña: <strong>123456</strong>
    </p>
  </div>
`

// Datos hardcodeados
const VALID_USER = 'admin'
const VALID_PASS = '123456'

const form = document.getElementById('loginForm')
const message = document.getElementById('message')
const passwordInput = document.getElementById('password')
const toggleBtn = document.getElementById('togglePassword')

// Mostrar / ocultar contraseña
toggleBtn.addEventListener('click', () => {
  const isPassword = passwordInput.type === 'password'
  passwordInput.type = isPassword ? 'text' : 'password'
  toggleBtn.textContent = isPassword ? '🙈' : '👁️'
})

// Manejo del formulario
form.addEventListener('submit', (e) => {
  e.preventDefault()

  const username = document.getElementById('username').value.trim()
  const password = passwordInput.value

  if (username === VALID_USER && password === VALID_PASS) {
    message.textContent = '¡Login exitoso! Bienvenido.'
    message.className = 'message success'
  } else {
    message.textContent = 'Usuario o contraseña incorrectos'
    message.className = 'message error'
  }
})