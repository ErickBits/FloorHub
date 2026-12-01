import { useCallback, useEffect, useMemo, useState } from 'react';
import { api } from '../api.js';
import { matches, SearchBox, SearchSelect } from '../components/SearchSelect.jsx';
import { ConnectionBadge, PageHeader, Shell } from '../components/Shell.jsx';
import { Icon } from '../components/Icon.jsx';
import { Elapsed } from '../components/Tick.jsx';
import { formatDateTime, formatDuration, HELP_STATUS, HELP_TYPES } from '../format.js';
import { HelpReplies, ReplyForm } from '../components/HelpReplies.jsx';
import { navigate, useHashRoute } from '../router.js';
import { useSocket } from '../useSocket.js';

function HelpQueue({ requests, user, onClaim, onResolve, onReply }) {
  const open = requests.filter((request) => request.status !== 'resolved');
  const resolved = requests.filter((request) => request.status === 'resolved');
  return (
    <div className="split split-wide">
    <section className="card">
      <h2><Icon name="inbox" /> Solicitudes abiertas <span className="badge">{open.length}</span></h2>
      {open.length === 0 && <p className="muted empty-state">No hay solicitudes abiertas. Todo en orden.</p>}
      <ul className="queue">
        {open.map((request) => (
          <li key={request.id} className={`queue-item queue-priority-${request.priority}`}>
            <div className="row-between">
              <strong>{request.agent_name}</strong>
              <span className={`badge ${request.status === 'pending' ? 'badge-warning' : 'badge-info'}`}>{HELP_STATUS[request.status]}</span>
            </div>
            <div className="small muted">{HELP_TYPES[request.type]}</div>
            {request.status === 'in_progress' && request.claimed_by === user.id ? (
              <blockquote className="help-question">
                <span className="small muted">Consulta del agente</span>
                <p className="prewrap">{request.summary}</p>
              </blockquote>
            ) : (
              <p>{request.summary}</p>
            )}
            <HelpReplies replies={request.replies} userId={user.id} />
            {request.status === 'in_progress' && request.claimed_by === user.id && (
              <ReplyForm
                onSend={(body) => onReply(request.id, body)}
                label="Mensaje para el agente"
                placeholder="Responde la consulta; la conversación sigue abierta hasta que resuelvas"
              />
            )}
            <div className="row-between">
              <span className="small muted">
                {request.status === 'pending' ? <>Esperando <Elapsed since={request.created_at} /></> : <>Atiende {request.supervisor_name}</>}
              </span>
              {request.status === 'pending' && (
                <button type="button" className="button button-primary" onClick={() => onClaim(request.id)}>Tomar</button>
              )}
              {request.status === 'in_progress' && request.claimed_by === user.id && (
                <button type="button" className="button" onClick={() => onResolve(request.id)}>Resolver</button>
              )}
            </div>
          </li>
        ))}
      </ul>
    </section>
    <aside className="card">
      <h2><Icon name="check" /> Resueltas (24 h)</h2>
      {resolved.length === 0 && <p className="muted small">Aún no se resuelven solicitudes hoy.</p>}
      <ul className="history">
        {resolved.map((request) => (
          <li key={request.id}>
            <strong className="small">{request.agent_name}</strong>
            <span className="small muted">Espera {formatDuration(request.wait_seconds)} · atención {formatDuration(request.resolution_seconds)}</span>
          </li>
        ))}
      </ul>
    </aside>
    </div>
  );
}

function Presence({ agents }) {
  const [query, setQuery] = useState('');
  const [onlyOnline, setOnlyOnline] = useState(false);
  const visible = agents.filter((agent) => (!onlyOnline || agent.online) && matches(query, agent.full_name));
  return (
    <section className="card">
      <div className="toolbar">
        <SearchBox value={query} onChange={setQuery} placeholder="Buscar agente…" />
        <label className="checkbox">
          <input type="checkbox" checked={onlyOnline} onChange={(e) => setOnlyOnline(e.target.checked)} />
          Solo conectados
        </label>
      </div>
      {visible.length === 0 && <p className="muted">Ningún agente coincide.</p>}
      <ul className="presence">
        {visible.map((agent) => (
          <li key={agent.id} className={agent.online ? 'presence-on' : ''}>
            <span className="avatar avatar-sm" aria-hidden="true">
              {agent.full_name.split(/\s+/).slice(0, 2).map((word) => word[0]).join('')}
              <span className={`dot ${agent.online ? 'dot-on' : 'dot-off'}`} />
            </span>
            <span className="presence-name">
              {agent.full_name}
              <span className="small muted">{agent.online ? 'Conectado' : 'Desconectado'}</span>
            </span>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Composer({ directory, onPublished, notify }) {
  const empty = { title: '', body: '', priority: 'info', reminderIntervalMinutes: 5, target: '' };
  const [form, setForm] = useState(empty);
  const [busy, setBusy] = useState(false);
  const set = (field) => (event) => setForm({ ...form, [field]: event.target.value });

  const targetOptions = useMemo(() => {
    const campaignName = Object.fromEntries(directory.campaigns.map((item) => [item.id, item.name]));
    const teamName = Object.fromEntries(directory.teams.map((item) => [item.id, item.name]));
    return [
      ...directory.campaigns.map((item) => ({ value: `campaign:${item.id}`, label: item.name, group: 'Campañas' })),
      ...directory.teams.map((item) => ({ value: `team:${item.id}`, label: item.name, hint: campaignName[item.campaign_id], group: 'Equipos' })),
      ...directory.agents.map((item) => ({ value: `user:${item.id}`, label: item.full_name, hint: teamName[item.team_id], group: 'Agentes' })),
    ];
  }, [directory]);

  async function submit(event) {
    event.preventDefault();
    const [kind, id] = form.target.split(':');
    const targets = { campaignIds: [], teamIds: [], userIds: [] };
    targets[`${kind}Ids`] = [id];
    setBusy(true);
    try {
      await api('/announcements', {
        method: 'POST',
        body: {
          title: form.title,
          body: form.body,
          priority: form.priority,
          targets,
          ...(form.priority === 'critical' ? { reminderIntervalMinutes: Number(form.reminderIntervalMinutes) } : {}),
        },
      });
      setForm(empty);
      notify('Comunicado publicado', 'success');
      onPublished();
      navigate('comunicados');
    } catch (failure) {
      notify(failure.message, 'error');
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="split">
    <section className="card">
      <h2><Icon name="megaphone" /> Redactar</h2>
      <form className="stack" onSubmit={submit}>
        <label className="field">
          Título
          <input required maxLength={200} value={form.title} onChange={set('title')} />
        </label>
        <label className="field">
          Mensaje
          <textarea required maxLength={5000} rows={3} value={form.body} onChange={set('body')} />
        </label>
        <div className="form-row">
          <div className="field">
            <label htmlFor="announcement-target">Dirigido a</label>
            <SearchSelect
              id="announcement-target"
              required
              options={targetOptions}
              value={form.target}
              onChange={(target) => setForm((current) => ({ ...current, target }))}
              placeholder="Busca una campaña, equipo o agente…"
            />
          </div>
          <label className="field">
            Prioridad
            <select value={form.priority} onChange={set('priority')}>
              <option value="info">Informativo</option>
              <option value="critical">Crítico</option>
            </select>
          </label>
          {form.priority === 'critical' && (
            <label className="field">
              Recordar cada (min)
              <input type="number" min={1} max={240} required value={form.reminderIntervalMinutes} onChange={set('reminderIntervalMinutes')} />
            </label>
          )}
        </div>
        <div className="form-actions">
          <button type="submit" className="button button-primary" disabled={busy}>Publicar comunicado</button>
        </div>
      </form>
    </section>
    <aside className="card preview">
      <h2><Icon name="eye" /> Vista previa</h2>
      <p className="muted small">Así lo verá el agente.</p>
      <article className={`card announcement ${form.priority === 'critical' ? 'announcement-critical announcement-pending' : ''}`}>
        <span className={`badge ${form.priority === 'critical' ? 'badge-critical' : 'badge-info'}`}>
          {form.priority === 'critical' ? 'Crítico' : 'Informativo'}
        </span>
        <h3 className={form.title ? '' : 'placeholder'}>{form.title || 'Título del comunicado'}</h3>
        <p className={`prewrap announcement-body ${form.body ? '' : 'placeholder'}`}>{form.body || 'El mensaje aparecerá aquí mientras escribes.'}</p>
        <span className="button button-sm" aria-hidden="true"><Icon name="check" size={14} /> Leí y entendí</span>
      </article>
      {form.priority === 'critical' && (
        <p className="notice notice-critical small">Se recordará cada {form.reminderIntervalMinutes || '—'} min a quien no lo confirme.</p>
      )}
    </aside>
    </div>
  );
}

function AnnouncementStatus({ status }) {
  return (
    <div className="status-detail">
      <div className="progress" role="progressbar" aria-valuenow={status.percent} aria-valuemin={0} aria-valuemax={100}>
        <div className="progress-bar" style={{ width: `${status.percent}%` }} />
      </div>
      <div className="two-lists">
        <div>
          <h4>Sin confirmar ({status.pending.length})</h4>
          <ul className="plain-list small">
            {status.pending.map((person) => (
              <li key={person.id}>
                {person.full_name}
                {person.reminder_count > 0 && <span className="muted"> · {person.reminder_count} recordatorio(s)</span>}
              </li>
            ))}
          </ul>
        </div>
        <div>
          <h4>Confirmaron ({status.acknowledged.length})</h4>
          <ul className="plain-list small">
            {status.acknowledged.map((person) => (
              <li key={person.id}>{person.full_name} <span className="muted">· {formatDateTime(person.acknowledged_at)}</span></li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}

function Announcements({ announcements, statuses, expandedId, onToggle }) {
  const [query, setQuery] = useState('');
  const visible = announcements.filter((item) => matches(query, item.title));
  return (
    <section className="card">
      <div className="toolbar"><SearchBox value={query} onChange={setQuery} placeholder="Buscar por título…" /></div>
      {announcements.length === 0 && <p className="muted">Aún no hay comunicados.</p>}
      {announcements.length > 0 && visible.length === 0 && <p className="muted">Ningún comunicado coincide.</p>}
      <ul className="announcement-list">
        {visible.map((item) => {
          const status = statuses[item.id];
          const total = status?.total ?? item.recipients_count;
          const acknowledged = status?.acknowledgedCount ?? item.acks_count;
          const percent = status?.percent ?? (total === 0 ? 0 : Math.round((acknowledged / total) * 100));
          return (
            <li key={item.id}>
              <button type="button" className="announcement-row" aria-expanded={expandedId === item.id} onClick={() => onToggle(item.id)}>
                <span className={`badge ${item.priority === 'critical' ? 'badge-critical' : 'badge-info'}`}>
                  {item.priority === 'critical' ? 'Crítico' : 'Info'}
                </span>
                <span className="announcement-title">{item.title}</span>
                <span className="mini-progress" aria-hidden="true"><span style={{ width: `${percent}%` }} /></span>
                <span className="tabular small"><strong>{percent}%</strong> · {acknowledged}/{total}</span>
                <span className="chevron" aria-hidden="true" />
              </button>
              {expandedId === item.id && status && <AnnouncementStatus status={status} />}
            </li>
          );
        })}
      </ul>
    </section>
  );
}

export function SupervisorView({ user, notify, onLogout }) {
  const [pageId = 'cola', subPage] = useHashRoute();
  const [directory, setDirectory] = useState({ campaigns: [], teams: [], agents: [] });
  const [requests, setRequests] = useState([]);
  const [agents, setAgents] = useState([]);
  const [announcements, setAnnouncements] = useState([]);
  const [statuses, setStatuses] = useState({});
  const [expandedId, setExpandedId] = useState(null);

  const loadAnnouncements = useCallback(async () => {
    const { announcements: list } = await api('/announcements');
    setAnnouncements(list);
  }, []);

  const loadStatus = useCallback(async (id) => {
    const { status } = await api(`/announcements/${id}/status`);
    setStatuses((current) => ({ ...current, [id]: status }));
  }, []);

  const reload = useCallback(async () => {
    try {
      const [help, presence, directoryData] = await Promise.all([
        api('/help-requests'), api('/presence'), api('/directory'), loadAnnouncements(),
      ]);
      setRequests(help.requests);
      setAgents(presence.agents);
      setDirectory(directoryData);
    } catch (failure) {
      notify(failure.message, 'error');
    }
  }, [loadAnnouncements, notify]);

  const refreshQueue = useCallback(() => {
    api('/help-requests').then((data) => setRequests(data.requests)).catch(() => {});
  }, []);

  const connected = useSocket(
    {
      'help:created': (request) => {
        refreshQueue();
        notify(`${request.agent_name} levantó la mano`, 'info');
      },
      'help:claimed': refreshQueue,
      'help:resolved': refreshQueue,
      'help:replied': (request) => {
        refreshQueue();
        const last = request.replies.at(-1);
        if (request.claimed_by === user.id && last?.author_id === request.agent_id) {
          notify(`${request.agent_name} te escribió`, 'info');
        }
      },
      'presence:changed': ({ userId, online }) => {
        setAgents((current) => current.map((agent) => (agent.id === userId ? { ...agent, online } : agent)));
      },
      'announcement:published': () => {
        loadAnnouncements().catch(() => {});
      },
      'announcement:acknowledged': ({ announcementId }) => {
        // Se actualizan el total de la lista y, si está abierto, el detalle.
        loadStatus(announcementId).catch(() => {});
        loadAnnouncements().catch(() => {});
      },
    },
    reload,
  );

  useEffect(() => {
    if (expandedId) loadStatus(expandedId).catch((failure) => notify(failure.message, 'error'));
  }, [expandedId, loadStatus, notify]);

  async function claim(id) {
    try {
      await api(`/help-requests/${id}/claim`, { method: 'POST' });
    } catch (failure) {
      notify(failure.message, failure.status === 409 ? 'warning' : 'error');
    }
    refreshQueue();
  }

  async function resolve(id) {
    try {
      await api(`/help-requests/${id}/resolve`, { method: 'POST' });
    } catch (failure) {
      notify(failure.message, 'error');
    }
    refreshQueue();
  }

  async function reply(id, body) {
    try {
      const { request } = await api(`/help-requests/${id}/replies`, { method: 'POST', body: { body } });
      setRequests((current) => current.map((item) => (item.id === id ? request : item)));
    } catch (failure) {
      notify(failure.message, 'error');
      throw failure;
    }
  }

  const pendingCount = requests.filter((item) => item.status === 'pending').length;
  const onlineCount = agents.filter((agent) => agent.online).length;
  const pages = [
    { id: 'cola', label: 'Cola de ayuda', section: 'Piso', icon: 'inbox', badge: pendingCount, badgeTone: 'badge-warning' },
    { id: 'presencia', label: 'Presencia', section: 'Piso', badge: `${onlineCount}/${agents.length}` },
    { id: 'comunicados/nuevo', label: 'Nuevo comunicado', section: 'Comunicados', icon: 'megaphone' },
    { id: 'comunicados', label: 'Comunicados publicados', section: 'Comunicados' },
  ];
  const inProgressCount = requests.filter((item) => item.status === 'in_progress').length;
  const resolvedCount = requests.filter((item) => item.status === 'resolved').length;
  const criticalCount = announcements.filter((item) => item.priority === 'critical').length;
  const totals = announcements.reduce((sum, item) => ({
    recipients: sum.recipients + Number(item.recipients_count ?? 0), acks: sum.acks + Number(item.acks_count ?? 0),
  }), { recipients: 0, acks: 0 });
  const ackRate = totals.recipients === 0 ? '—' : `${Math.round((totals.acks / totals.recipients) * 100)}%`;
  const queueStats = [
    { label: 'En espera', value: pendingCount, icon: 'clock', tone: pendingCount > 0 ? 'warning' : undefined },
    { label: 'En atención', value: inProgressCount, icon: 'chat', tone: 'info' },
    { label: 'Resueltas (24 h)', value: resolvedCount, icon: 'check', tone: 'success' },
    { label: 'Agentes conectados', value: `${onlineCount}/${agents.length}`, icon: 'users' },
  ];
  const routeId = subPage ? `${pageId}/${subPage}` : pageId;
  const currentId = pages.some((page) => page.id === routeId) ? routeId : 'cola';

  const content = {
    cola: (
      <>
        <PageHeader title="Cola de ayuda" description={`${pendingCount} solicitud(es) en espera, ordenadas por prioridad.`} stats={queueStats} />
        <HelpQueue requests={requests} user={user} onClaim={claim} onResolve={resolve} onReply={reply} />
      </>
    ),
    presencia: (
      <>
        <PageHeader
          title="Presencia"
          description={`${onlineCount} de ${agents.length} agentes conectados.`}
          stats={[
            { label: 'Conectados', value: onlineCount, icon: 'users', tone: 'success' },
            { label: 'Desconectados', value: agents.length - onlineCount, icon: 'clock' },
            { label: 'Total de agentes', value: agents.length, icon: 'layers' },
          ]}
        />
        <Presence agents={agents} />
      </>
    ),
    'comunicados/nuevo': (
      <>
        <PageHeader title="Nuevo comunicado" description="Los comunicados críticos se recuerdan a quien no los haya confirmado." />
        <Composer directory={directory} onPublished={loadAnnouncements} notify={notify} />
      </>
    ),
    comunicados: (
      <>
        <PageHeader
          title="Comunicados publicados"
          description="Abre un comunicado para ver quién lo confirmó."
          stats={[
            { label: 'Publicados', value: announcements.length, icon: 'megaphone' },
            { label: 'Críticos', value: criticalCount, icon: 'bolt', tone: 'critical' },
            { label: 'Confirmación global', value: ackRate, icon: 'check', tone: 'success' },
          ]}
        />
        <Announcements
          announcements={announcements}
          statuses={statuses}
          expandedId={expandedId}
          onToggle={(id) => setExpandedId((current) => (current === id ? null : id))}
        />
      </>
    ),
  };

  return (
    <Shell user={user} onLogout={onLogout} pages={pages} currentId={currentId} status={<ConnectionBadge connected={connected} />}>
      {content[currentId]}
    </Shell>
  );
}
