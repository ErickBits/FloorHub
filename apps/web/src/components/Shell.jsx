import { createContext, useContext, useState } from 'react';
import { createPortal } from 'react-dom';
import { ROLE_LABELS } from '../format.js';
import { href } from '../router.js';
import { useTheme } from '../theme.js';
import { Icon } from './Icon.jsx';
import { Logo } from './Logo.jsx';

// La cabecera de cada página se dibuja dentro de la franja superior del Shell.
const HeroContext = createContext(null);

const initials = (name) => name.split(/\s+/).filter(Boolean).slice(0, 2).map((word) => word[0]).join('').toUpperCase();

// Agrupa las páginas por sección; sin secciones, cada página es su propio módulo.
function groupModules(pages) {
  const modules = [];
  for (const page of pages) {
    const key = page.section ?? page.id;
    let module = modules.find((item) => item.key === key);
    if (!module) {
      module = { key, label: page.section ?? page.label, icon: page.icon, pages: [] };
      modules.push(module);
    }
    module.pages.push(page);
  }
  return modules;
}

export function ThemeToggle({ className = '' }) {
  const { theme, toggle } = useTheme();
  const label = theme === 'dark' ? 'Cambiar a tema claro' : 'Cambiar a tema oscuro';
  return (
    <button type="button" className={`icon-button theme-toggle ${className}`} onClick={toggle} aria-label={label} title={label}>
      <Icon name={theme === 'dark' ? 'sun' : 'moon'} key={theme} />
    </button>
  );
}

// Estructura común: barra superior con un módulo por sección y subpáginas debajo.
// pages: [{ id, label, section?, icon?, badge?, badgeTone? }]
export function Shell({ user, onLogout, pages, currentId, status, children }) {
  const [heroNode, setHeroNode] = useState(null);
  const modules = groupModules(pages);
  const current = modules.find((module) => module.pages.some((page) => page.id === currentId)) ?? modules[0];

  return (
    <HeroContext.Provider value={heroNode}>
      <div className="shell">
        <header className="topbar">
          <div className="bar-inner">
            <a className="brand" href={href(pages[0].id)}>
              <span className="brand-mark"><Logo size={30} /></span>
              Alza
            </a>
            <nav className="tabs" aria-label="Módulos">
              {modules.map((module) => {
                const active = module === current;
                const badgePage = module.pages.find((page) => page.badge && page.badgeTone);
                return (
                  <a
                    key={module.key}
                    href={href(module.pages[0].id)}
                    className={`tab ${active ? 'tab-active' : ''}`}
                    aria-current={active ? 'page' : undefined}
                  >
                    {module.icon && <Icon name={module.icon} size={17} />}
                    <span>{module.label}</span>
                    {badgePage && <span className={`badge badge-solid ${badgePage.badgeTone}`}>{badgePage.badge}</span>}
                  </a>
                );
              })}
            </nav>
            <div className="topbar-actions">
              {status}
              <ThemeToggle />
              <div className="user-chip">
                <span className="avatar" aria-hidden="true">{initials(user.fullName)}</span>
                <span className="user-meta">
                  <strong>{user.fullName}</strong>
                  <span>{ROLE_LABELS[user.role]}</span>
                </span>
              </div>
              <button type="button" className="icon-button" onClick={onLogout} aria-label="Salir" title="Salir">
                <Icon name="logout" />
              </button>
            </div>
          </div>
        </header>
        <section className="hero">
          <div className="hero-inner">
            {current.pages.length > 1 && (
              <nav className="subnav" aria-label={current.label}>
                {current.pages.map((page) => (
                  <a
                    key={page.id}
                    href={href(page.id)}
                    className={`subnav-link ${page.id === currentId ? 'subnav-link-active' : ''}`}
                    aria-current={page.id === currentId ? 'page' : undefined}
                  >
                    {page.label}
                    {page.badge ? <span className={`badge ${page.badgeTone ?? ''}`}>{page.badge}</span> : null}
                  </a>
                ))}
              </nav>
            )}
            <div ref={setHeroNode} className="hero-slot" />
          </div>
        </section>
        <main className="content" key={currentId}>{children}</main>
      </div>
    </HeroContext.Provider>
  );
}

// stats: [{ label, value, icon?, tone? }] — indicadores rápidos de la página.
export function PageHeader({ title, description, actions, stats }) {
  const heroNode = useContext(HeroContext);
  const header = (
    <div className="page-header">
      <div className="page-heading">
        <div className="page-title">
          <h1>{title}</h1>
          {description && <p>{description}</p>}
        </div>
        {actions && <div className="page-actions">{actions}</div>}
      </div>
      {stats?.length > 0 && (
        <dl className="stats">
          {stats.map((stat) => (
            <div key={stat.label} className={`stat ${stat.tone ? `stat-${stat.tone}` : ''}`}>
              {stat.icon && <span className="stat-icon"><Icon name={stat.icon} size={18} /></span>}
              <div>
                <dt>{stat.label}</dt>
                <dd className="tabular">{stat.value}</dd>
              </div>
            </div>
          ))}
        </dl>
      )}
    </div>
  );
  return heroNode ? createPortal(header, heroNode) : header;
}

export function ConnectionBadge({ connected }) {
  return (
    <span className={`connection ${connected ? 'connection-on' : 'connection-off'}`}>
      <span className="connection-dot" aria-hidden="true" />
      <span className="connection-label">{connected ? 'Disponible' : 'Reconectando…'}</span>
    </span>
  );
}
