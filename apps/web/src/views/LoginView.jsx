import { useState } from 'react';
import { api, session } from '../api.js';
import { Icon } from '../components/Icon.jsx';
import { Logo } from '../components/Logo.jsx';
import { ThemeToggle } from '../components/Shell.jsx';

export function LoginView({ onLogin }) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const { token } = await api('/auth/login', { method: 'POST', body: { email, password } });
      session.token = token;
      const { user } = await api('/auth/me');
      onLogin(user);
    } catch (failure) {
      session.token = null;
      setError(failure.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="login-screen">
      <ThemeToggle className="login-theme" />
      <section className="login-brand" aria-hidden="true">
        <div className="brand brand-large">
          <span className="brand-mark"><Logo size={42} /></span>
          Alza
        </div>
        <div className="login-pitch">
          <h2>El piso de operaciones, conectado en tiempo real.</h2>
          <ul className="login-features">
            <li><span><Icon name="megaphone" /></span>Comunicados críticos con confirmación de lectura.</li>
            <li><span><Icon name="hand" /></span>Ayuda en vivo: el agente levanta la mano y un supervisor responde.</li>
            <li><span><Icon name="users" /></span>Presencia del equipo al instante.</li>
          </ul>
        </div>
        <p className="login-foot">Comunicados y ayuda en vivo para el piso de operaciones.</p>
      </section>
      <section className="login-panel">
        <form className="login" onSubmit={submit}>
          <div>
            <h1>Inicia sesión</h1>
            <p className="muted">Usa el correo y la contraseña que te asignó el administrador.</p>
          </div>
          <label className="field">
            Correo
            <input type="email" required autoComplete="username" autoFocus value={email} onChange={(e) => setEmail(e.target.value)} placeholder="nombre.apellido@floorhub.com" />
          </label>
          <label className="field">
            Contraseña
            <input type="password" required autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} />
          </label>
          {error && <p className="notice notice-critical" role="alert">{error}</p>}
          <button type="submit" className="button button-primary button-lg" disabled={busy}>
            {busy ? 'Entrando…' : 'Entrar'}
          </button>
        </form>
      </section>
    </div>
  );
}
