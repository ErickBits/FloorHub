import { useCallback, useState } from 'react';
import { api } from '../api.js';
import { HelpReplies, ReplyForm } from '../components/HelpReplies.jsx';
import { Icon } from '../components/Icon.jsx';
import { Elapsed } from '../components/Tick.jsx';
import { ConnectionBadge, PageHeader, Shell } from '../components/Shell.jsx';
import { formatDateTime, formatDuration, HELP_STATUS, HELP_TYPES } from '../format.js';
import { useHashRoute } from '../router.js';
import { useSocket } from '../useSocket.js';

function AnnouncementCard({ announcement, onAcknowledge, reminded }) {
  const isCritical = announcement.priority === 'critical';
  const pendingAck = isCritical && !announcement.acknowledged_at;
  return (
    <article className={`card announcement ${isCritical ? 'announcement-critical' : ''} ${pendingAck ? 'announcement-pending' : ''} ${reminded ? 'announcement-reminded' : ''}`}>
      <div className="row-between">
        <span className={`badge ${isCritical ? 'badge-critical' : 'badge-info'}`}>
          {isCritical ? 'Crítico' : 'Informativo'}
        </span>
        <span className="muted small">{announcement.author_name} · {formatDateTime(announcement.published_at)}</span>
      </div>
      <h3>{announcement.title}</h3>
      <p className="prewrap announcement-body">{announcement.body}</p>
      {reminded && pendingAck && <p className="notice notice-warning small">Recordatorio: este comunicado sigue sin confirmar.</p>}
      <div className="announcement-footer">
        {announcement.acknowledged_at ? (
          <p className="success small acknowledged"><Icon name="check" size={16} /> Confirmado el {formatDateTime(announcement.acknowledged_at)}</p>
        ) : (
          <button type="button" className={`button ${isCritical ? 'button-primary' : ''}`} onClick={() => onAcknowledge(announcement.id)}>
            <Icon name="check" size={16} /> Leí y entendí
          </button>
        )}
      </div>
    </article>
  );
}

function HelpPanel({ requests, user, onCreate, onReply }) {
  const [type, setType] = useState('difficult_customer');
  const [summary, setSummary] = useState('');
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);
  const active = requests.find((request) => request.status !== 'resolved');

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await onCreate({ type, summary });
      setSummary('');
    } catch (failure) {
      setError(failure.message);
    } finally {
      setBusy(false);
    }
  }

  const resolved = requests.filter((request) => request.status === 'resolved');
  return (
    <div className="split">
      <section className="card">
        <h2><Icon name={active ? 'chat' : 'hand'} /> {active ? 'Tu solicitud' : 'Nueva solicitud'}</h2>
        {active ? (
          <div className={`help-status help-status-${active.status}`}>
            <strong>{HELP_STATUS[active.status]}</strong>
            <p>{HELP_TYPES[active.type]}: {active.summary}</p>
            {active.status === 'pending' ? (
              <p className="small">Esperando supervisor · <Elapsed since={active.created_at} /></p>
            ) : (
              <p className="small"><strong>{active.supervisor_name}</strong> tomó tu solicitud. Esperaste {formatDuration(active.wait_seconds)}.</p>
            )}
            <HelpReplies replies={active.replies} userId={user.id} />
            {active.status === 'in_progress' && (
              <ReplyForm
                onSend={(body) => onReply(active.id, body)}
                label={`Mensaje para ${active.supervisor_name}`}
                placeholder="Responde a tu supervisor o pide más detalles"
              />
            )}
          </div>
        ) : (
          <form onSubmit={submit} className="stack">
            <label className="field">
              ¿Qué necesitas?
              <select value={type} onChange={(e) => setType(e.target.value)}>
                {Object.entries(HELP_TYPES).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
              </select>
            </label>
            <label className="field">
              Resumen
              <textarea required maxLength={500} rows={3} value={summary} onChange={(e) => setSummary(e.target.value)} placeholder="Cuéntale en una línea al supervisor qué pasa" />
            </label>
            {error && <p className="error" role="alert">{error}</p>}
            <button type="submit" className="button button-primary" disabled={busy}>Solicitar ayuda</button>
          </form>
        )}
      </section>
      <aside className="card">
        <h2><Icon name={resolved.length ? 'check' : 'bolt'} /> {resolved.length ? 'Resueltas recientemente' : 'Cómo funciona'}</h2>
        {resolved.length === 0 ? (
          <ol className="steps small">
            <li><strong>Levanta la mano</strong><span className="muted">Elige el tipo de ayuda y resume qué pasa.</span></li>
            <li><strong>Un supervisor la toma</strong><span className="muted">Las solicitudes se atienden por prioridad.</span></li>
            <li><strong>Conversen aquí</strong><span className="muted">El chat sigue abierto hasta que se resuelva.</span></li>
          </ol>
        ) : (
          <ul className="history">
            {resolved.map((request) => (
              <li key={request.id}>
                <div className="row-between">
                  <strong className="small">{HELP_TYPES[request.type]}</strong>
                  <span className="badge badge-success">Resuelta</span>
                </div>
                <span className="small muted">Espera {formatDuration(request.wait_seconds)} · atención {formatDuration(request.resolution_seconds)}</span>
                <HelpReplies replies={request.replies} userId={user.id} />
              </li>
            ))}
          </ul>
        )}
      </aside>
    </div>
  );
}

export function AgentView({ user, notify, onLogout }) {
  const [pageId = 'comunicados'] = useHashRoute();
  const [announcements, setAnnouncements] = useState([]);
  const [requests, setRequests] = useState([]);
  const [reminded, setReminded] = useState(() => new Set());
  const [loaded, setLoaded] = useState(false);

  const reload = useCallback(async () => {
    try {
      const [announcementData, requestData] = await Promise.all([api('/announcements'), api('/help-requests')]);
      setAnnouncements(announcementData.announcements);
      setRequests(requestData.requests);
      setLoaded(true);
    } catch (failure) {
      notify(failure.message, 'error');
    }
  }, [notify]);

  const upsertRequest = (request) => {
    setRequests((current) => [request, ...current.filter((item) => item.id !== request.id)]);
  };

  const connected = useSocket(
    {
      'announcement:new': (announcement) => {
        setAnnouncements((current) => [announcement, ...current.filter((item) => item.id !== announcement.id)]);
        notify(`Nuevo comunicado: ${announcement.title}`, announcement.priority === 'critical' ? 'critical' : 'info');
      },
      'announcement:reminder': ({ announcementId, title }) => {
        setReminded((current) => new Set(current).add(announcementId));
        notify(`Recordatorio: confirma «${title}»`, 'critical');
      },
      'help:created': upsertRequest,
      'help:claimed': (request) => {
        upsertRequest(request);
        notify(`${request.supervisor_name} tomó tu solicitud`, 'success');
      },
      'help:replied': (request) => {
        upsertRequest(request);
        if (request.replies.at(-1)?.author_id !== user.id) notify(`${request.supervisor_name} te escribió`, 'info');
      },
      'help:resolved': (request) => {
        upsertRequest(request);
        notify('Tu solicitud quedó resuelta', 'success');
      },
    },
    reload,
  );

  async function acknowledge(id) {
    try {
      const { acknowledgedAt } = await api(`/announcements/${id}/ack`, { method: 'POST' });
      setAnnouncements((current) => current.map((item) => (
        item.id === id ? { ...item, acknowledged_at: acknowledgedAt } : item
      )));
    } catch (failure) {
      notify(failure.message, 'error');
    }
  }

  async function createRequest(input) {
    const { request } = await api('/help-requests', { method: 'POST', body: input });
    upsertRequest(request);
  }

  async function reply(id, body) {
    try {
      const { request } = await api(`/help-requests/${id}/replies`, { method: 'POST', body: { body } });
      upsertRequest(request);
    } catch (failure) {
      notify(failure.message, 'error');
      throw failure;
    }
  }

  const pendingCount = announcements.filter((item) => item.priority === 'critical' && !item.acknowledged_at).length;
  const activeRequest = requests.find((request) => request.status !== 'resolved');
  const pages = [
    { id: 'comunicados', label: 'Comunicados', icon: 'megaphone', badge: pendingCount, badgeTone: 'badge-critical' },
    { id: 'ayuda', label: 'Levantar la mano', icon: 'hand', badge: activeRequest ? HELP_STATUS[activeRequest.status] : null, badgeTone: 'badge-warning' },
  ];
  const acknowledgedCount = announcements.filter((item) => item.acknowledged_at).length;
  const resolvedRequests = requests.filter((request) => request.status === 'resolved');
  const currentId = pages.some((page) => page.id === pageId) ? pageId : 'comunicados';

  return (
    <Shell user={user} onLogout={onLogout} pages={pages} currentId={currentId} status={<ConnectionBadge connected={connected} />}>
      {currentId === 'ayuda' ? (
        <>
          <PageHeader
            title="Levantar la mano"
            description="Pide ayuda a tu supervisor. Las solicitudes se atienden por prioridad."
            stats={[
              { label: 'Estado actual', value: activeRequest ? HELP_STATUS[activeRequest.status] : 'Sin solicitud', icon: 'hand', tone: activeRequest ? 'warning' : undefined },
              { label: 'Resueltas recientes', value: resolvedRequests.length, icon: 'check', tone: 'success' },
              { label: 'Última espera', value: formatDuration(resolvedRequests[0]?.wait_seconds), icon: 'clock' },
            ]}
          />
          <HelpPanel requests={requests} user={user} onCreate={createRequest} onReply={reply} />
        </>
      ) : (
        <>
          <PageHeader
            title="Comunicados"
            description={pendingCount > 0 ? `Tienes ${pendingCount} comunicado(s) crítico(s) por confirmar.` : 'Estás al día con los comunicados.'}
            stats={[
              { label: 'Críticos por confirmar', value: pendingCount, icon: 'bolt', tone: pendingCount > 0 ? 'critical' : undefined },
              { label: 'Comunicados', value: announcements.length, icon: 'megaphone' },
              { label: 'Confirmados', value: acknowledgedCount, icon: 'check', tone: 'success' },
            ]}
          />
          <section className="feed">
            {loaded && announcements.length === 0 && <p className="muted card empty-state">Aún no tienes comunicados.</p>}
            {announcements.map((announcement) => (
              <AnnouncementCard key={announcement.id} announcement={announcement} onAcknowledge={acknowledge} reminded={reminded.has(announcement.id)} />
            ))}
          </section>
        </>
      )}
    </Shell>
  );
}
