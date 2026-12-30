import {
  App,
  applyDocumentTheme,
  applyHostStyleVariables,
} from '@modelcontextprotocol/ext-apps';

interface GateItem {
  id: string;
  order: number;
  code: string;
  label: string;
  status: string;
  note: string;
  approved_by: string;
  updated_at: string;
}

interface AgentItem {
  id: string;
  alias: string;
  title: string;
  pole: string;
  status: string;
  task: string;
  summary: string;
  updated_at: string;
}

interface HandoffItem {
  id: string;
  from_agent: string;
  to_agent: string;
  title: string;
  facts: string[];
  hypotheses: string[];
  next_actions: string[];
  created_at: string;
}

interface ProofItem {
  id: string;
  agent: string;
  command: string;
  status: string;
  summary: string;
  created_at: string;
}

interface DecisionItem {
  id: string;
  type: string;
  actor: string;
  note: string;
  created_at: string;
}

interface MissionSummary {
  id: string;
  title: string;
  project: string;
  status: string;
  updated_at: string;
}

interface MissionDetail {
  id: string;
  title: string;
  goal: string;
  project: string;
  status: string;
  created_at: string;
  updated_at: string;
  gates: GateItem[];
  agents: AgentItem[];
  handoffs: HandoffItem[];
  proofs: ProofItem[];
  decisions: DecisionItem[];
}

interface Snapshot {
  server_version: string;
  active_mission_id: string | null;
  missions: MissionSummary[];
  mission: MissionDetail | null;
  default_agents?: AgentItem[];
  default_gates?: GateItem[];
}

const STATUS_LABELS: Record<string, string> = {
  idle: 'Prêt',
  researching: 'Enquête',
  waiting_go: 'Attente GO',
  working: 'En cours',
  reviewing: 'Revue',
  blocked: 'Bloqué',
  done: 'Terminé',
  locked: 'Verrouillée',
  pending: 'À valider',
  waiting_user: 'Attente GO',
  approved: 'Validée',
  skipped: 'Ignorée',
  failed: 'Échec',
  pass: 'PASS',
  fail: 'FAIL',
  active: 'Active',
  completed: 'Terminée',
};

const POLE_FILTERS: Array<{ id: string; label: string }> = [
  { id: 'all', label: 'Tous (16)' },
  { id: 'active', label: 'Actifs' },
  { id: 'business', label: 'Business & Data' },
  { id: 'product', label: 'Produit & Design' },
  { id: 'engineering', label: 'Ingénierie' },
  { id: 'ops', label: 'Sécurité & Ops' },
];

const app = new App({ name: 'DevilGate Control Panel', version: '4.0.0' }, {});

let snapshot: Snapshot | null = null;
let poleFilter = 'all';
let activeTab: 'handoffs' | 'proofs' | 'decisions' | 'agent' = 'handoffs';
let selectedAgentId = 'cto';
let toastMessage = '';
let canMessage = false;
let canUpdateContext = false;
let pollTimer: number | null = null;

function esc(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function fmtTime(iso: string): string {
  if (!iso) return '';
  try {
    const d = new Date(iso);
    return d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
  } catch {
    return iso;
  }
}

function statusPill(status: string): string {
  const label = STATUS_LABELS[status] || status;
  return `<span class="pill pill-${esc(status)}"><span class="pill-dot"></span>${esc(label)}</span>`;
}

function setToast(msg: string): void {
  toastMessage = msg;
  render();
  window.setTimeout(() => {
    if (toastMessage === msg) {
      toastMessage = '';
      render();
    }
  }, 3000);
}

function logoSvg(): string {
  return `<svg width="20" height="20" viewBox="0 0 64 64" fill="none" aria-hidden="true">
    <path d="M12 10 L20 18 L20 26 L12 20 Z" fill="#E11D48"/>
    <path d="M52 10 L44 18 L44 26 L52 20 Z" fill="#E11D48"/>
    <path d="M14 54 V28 L32 16 L50 28 V54 H42 V33 L32 26 L22 33 V54 Z" fill="#F8FAFC"/>
  </svg>`;
}

async function refreshState(missionId?: string): Promise<void> {
  try {
    const res = await app.callServerTool({
      name: 'devilgate_get_state',
      arguments: missionId ? { mission_id: missionId } : {},
    });
    if (res?.structuredContent) {
      snapshot = res.structuredContent as unknown as Snapshot;
      render();
    }
  } catch {
    // Silent during background refresh
  }
}

async function handleGateDecision(gateId: string, newStatus: 'approved' | 'waiting_user' | 'failed', note: string): Promise<void> {
  try {
    const res = await app.callServerTool({
      name: 'devilgate_app_set_gate',
      arguments: {
        gate: gateId,
        status: newStatus,
        note,
        mission_id: snapshot?.active_mission_id ?? undefined,
      },
    });
    if (res?.structuredContent) {
      snapshot = res.structuredContent as unknown as Snapshot;
    }
    setToast(newStatus === 'approved' ? `Porte ${gateId} validée !` : `Ajustement demandé sur ${gateId}`);
    if (canMessage) {
      const msg =
        newStatus === 'approved'
          ? `GO validé depuis le DevilGate Control Panel pour la porte "${gateId}". Tu peux passer à l'étape suivante.`
          : `Ajustement demandé depuis le DevilGate Control Panel sur la porte "${gateId}" : merci de réviser avant de continuer.`;
      await app.sendMessage({ role: 'user', content: [{ type: 'text', text: msg }] });
    }
  } catch (err) {
    setToast(`Erreur: ${err instanceof Error ? err.message : String(err)}`);
  }
}

async function handleSwitchMission(missionId: string): Promise<void> {
  try {
    const res = await app.callServerTool({
      name: 'devilgate_app_switch_mission',
      arguments: { mission_id: missionId },
    });
    if (res?.structuredContent) {
      snapshot = res.structuredContent as unknown as Snapshot;
      render();
    }
  } catch (err) {
    setToast(`Erreur: ${err instanceof Error ? err.message : String(err)}`);
  }
}

async function sendPromptToChat(text: string): Promise<void> {
  if (!canMessage) return;
  try {
    await app.sendMessage({ role: 'user', content: [{ type: 'text', text }] });
    setToast('Instruction envoyée dans le chat AGY.');
  } catch (err) {
    setToast(`Impossible d'envoyer: ${err instanceof Error ? err.message : String(err)}`);
  }
}

async function attachAgentContext(agent: AgentItem): Promise<void> {
  if (!canUpdateContext) return;
  try {
    const body = `Focus DevilGate sur ${agent.alias} (${agent.title}) — Statut: ${agent.status}. Tâche: ${agent.task || 'aucune'}. Synthèse: ${agent.summary || 'aucune'}.`;
    await app.updateModelContext({
      content: [
        {
          type: 'text',
          text: body,
          _meta: {
            'com.google.antigravity/ui': {
              label: `DevilGate ${agent.alias}`,
              description: agent.title,
            },
          },
        } as unknown as { type: 'text'; text: string },
      ],
    });
    setToast(`Contexte ${agent.alias} attaché à ton prochain message.`);
  } catch (err) {
    setToast(`Erreur contexte: ${err instanceof Error ? err.message : String(err)}`);
  }
}

function render(): void {
  const root = document.getElementById('app');
  if (!root) return;

  if (!snapshot) {
    root.innerHTML = `<div class="loading-box">Chargement de l'état DevilGate...</div>`;
    return;
  }

  const mission = snapshot.mission;
  const agents = mission ? mission.agents : snapshot.default_agents || [];
  const gates = mission ? mission.gates : snapshot.default_gates || [];
  const activeCount = agents.filter((a) => a.status !== 'idle').length;

  const filteredAgents = agents.filter((a) => {
    if (poleFilter === 'all') return true;
    if (poleFilter === 'active') return a.status !== 'idle';
    return a.pole === poleFilter;
  });

  const selectedAgent = agents.find((a) => a.id === selectedAgentId) || agents[0];

  const missionOptions = snapshot.missions
    .map(
      (m) =>
        `<option value="${esc(m.id)}" ${m.id === snapshot?.active_mission_id ? 'selected' : ''}>${esc(
          m.project ? `[${m.project}] ${m.title}` : m.title,
        )}</option>`,
    )
    .join('');

  const topbarHtml = `
    <header class="topbar">
      <div class="brand-wrap">
        <div class="brand-mark">${logoSvg()}</div>
        <div>
          <div class="brand-title">DevilGate Control Panel</div>
          <div class="brand-sub">v${esc(snapshot.server_version)} · 16 agents · ${activeCount} actif(s)</div>
        </div>
      </div>
      <div class="topbar-controls">
        ${toastMessage ? `<span class="toast">${esc(toastMessage)}</span>` : ''}
        ${
          snapshot.missions.length > 0
            ? `<select id="mission-select" class="select" aria-label="Mission active">${missionOptions}</select>`
            : ''
        }
        <button id="btn-refresh" class="btn" type="button">Actualiser</button>
      </div>
    </header>
  `;

  const missionHtml = mission
    ? `
      <section class="card">
        <div class="mission-head">
          <div>
            <h1 class="mission-title">${esc(mission.title)}</h1>
            <p class="mission-goal">${esc(mission.goal)}</p>
          </div>
          ${statusPill(mission.status)}
        </div>
        <div class="meta-row">
          <span>ID: ${esc(mission.id)}</span>
          ${mission.project ? `<span>· Projet: ${esc(mission.project)}</span>` : ''}
          <span>· Maj: ${esc(fmtTime(mission.updated_at))}</span>
        </div>
      </section>
    `
    : `
      <section class="card empty-state">
        <h2 class="mission-title">Aucune mission en cours</h2>
        <p class="mission-goal">Demande à ton chat AGY de lancer une mission DevilGate : les 4 Portes d'Airain, les 16 agents et leurs handoffs apparaîtront ici en direct.</p>
        ${
          canMessage
            ? `
          <div class="starter-grid">
            <button class="btn" data-starter="Lance une mission DevilGate avec devilgate-data pour diagnostiquer pourquoi nos nouveaux inscrits n'activent pas et proposer un plan P0 chiffré.">Audit activation (@data)</button>
            <button class="btn" data-starter="Lance une mission DevilGate avec devilgate-cto : cartographie le projet, pose-moi tes questions de clarification et propose un plan vérifiable avant tout code.">Cadrage & Plan (@cto)</button>
            <button class="btn" data-starter="Lance une mission DevilGate avec devilgate-cfo et devilgate-growth pour auditer sans filtre la rentabilité et le pricing du projet.">Red-Team Business (@cfo)</button>
          </div>
        `
            : ''
        }
      </section>
    `;

  const gatesHtml = `
    <section class="card">
      <div class="section-head">
        <span class="section-label">Les 4 Portes d'Airain</span>
      </div>
      <div class="gates-grid">
        ${gates
          .map((g) => {
            const canApprove =
              mission &&
              (g.id === 'explicit_go' || g.id === 'mockup') &&
              g.status !== 'approved' &&
              g.status !== 'locked';
            return `
              <div class="gate-card">
                <div class="gate-top">
                  <span class="gate-code">${esc(g.code)}</span>
                  ${statusPill(g.status)}
                </div>
                <div class="gate-name">${esc(g.label)}</div>
                <div class="gate-note">${esc(g.note || (g.approved_by ? `Par ${g.approved_by}` : 'En attente de progression'))}</div>
                ${
                  canApprove
                    ? `
                  <div class="gate-actions">
                    <button class="btn btn-primary btn-sm" data-gate-approve="${esc(g.id)}">Valider GO</button>
                    <button class="btn btn-sm" data-gate-revise="${esc(g.id)}">Ajuster</button>
                  </div>
                `
                    : ''
                }
              </div>
            `;
          })
          .join('')}
      </div>
    </section>
  `;

  const agentsHtml = `
    <section class="card">
      <div class="section-head">
        <span class="section-label">Équipe DevilGate (${filteredAgents.length})</span>
        <div class="filters">
          ${POLE_FILTERS.map(
            (f) =>
              `<button class="filter-btn ${poleFilter === f.id ? 'active' : ''}" data-pole="${f.id}" type="button">${esc(
                f.label,
              )}</button>`,
          ).join('')}
        </div>
      </div>
      <div class="agents-grid">
        ${filteredAgents
          .map(
            (a) => `
          <button class="agent-card ${a.id === selectedAgentId ? 'selected' : ''}" data-agent="${esc(a.id)}" type="button">
            <div class="agent-head">
              <span class="agent-alias">${esc(a.alias)}</span>
              ${statusPill(a.status)}
            </div>
            <div class="agent-role">${esc(a.title)}</div>
            <div class="agent-task">${esc(a.task || a.summary || 'Disponible')}</div>
          </button>
        `,
          )
          .join('')}
      </div>
    </section>
  `;

  const handoffs = mission ? [...mission.handoffs].reverse() : [];
  const proofs = mission ? [...mission.proofs].reverse() : [];
  const decisions = mission ? [...mission.decisions].reverse() : [];

  let tabBody = '';
  if (activeTab === 'handoffs') {
    tabBody =
      handoffs.length === 0
        ? `<div class="empty-state">Aucun handoff enregistré pour le moment.</div>`
        : `<div class="feed">${handoffs
            .map(
              (h) => `
          <div class="feed-item">
            <div class="feed-head">
              <span class="feed-title">${esc(h.from_agent)} → ${esc(h.to_agent)} · ${esc(h.title)}</span>
              <span class="feed-time">${esc(fmtTime(h.created_at))}</span>
            </div>
            ${
              h.facts.length
                ? `<div><strong>Faits vérifiés</strong><ul class="feed-list">${h.facts
                    .map((x) => `<li>${esc(x)}</li>`)
                    .join('')}</ul></div>`
                : ''
            }
            ${
              h.hypotheses.length
                ? `<div><strong>Hypothèses</strong><ul class="feed-list">${h.hypotheses
                    .map((x) => `<li>${esc(x)}</li>`)
                    .join('')}</ul></div>`
                : ''
            }
            ${
              h.next_actions.length
                ? `<div><strong>Actions suivantes</strong><ul class="feed-list">${h.next_actions
                    .map((x) => `<li>${esc(x)}</li>`)
                    .join('')}</ul></div>`
                : ''
            }
          </div>
        `,
            )
            .join('')}</div>`;
  } else if (activeTab === 'proofs') {
    tabBody =
      proofs.length === 0
        ? `<div class="empty-state">Aucune preuve d'exécution (tests/build/lint) enregistrée pour la Porte 04.</div>`
        : `<div class="feed">${proofs
            .map(
              (p) => `
          <div class="feed-item">
            <div class="feed-head">
              <span class="feed-title">${esc(p.agent)} · ${statusPill(p.status)}</span>
              <span class="feed-time">${esc(fmtTime(p.created_at))}</span>
            </div>
            <div class="mono-cmd">${esc(p.command)}</div>
            <div style="margin-top:6px;color:var(--dg-muted);font-size:12px;">${esc(p.summary)}</div>
          </div>
        `,
            )
            .join('')}</div>`;
  } else if (activeTab === 'decisions') {
    tabBody =
      decisions.length === 0
        ? `<div class="empty-state">Aucune décision tracée pour cette mission.</div>`
        : `<div class="feed">${decisions
            .map(
              (d) => `
          <div class="feed-item">
            <div class="feed-head">
              <span class="feed-title">${esc(d.actor)} · ${esc(d.note)}</span>
              <span class="feed-time">${esc(fmtTime(d.created_at))}</span>
            </div>
          </div>
        `,
            )
            .join('')}</div>`;
  } else if (selectedAgent) {
    tabBody = `
      <div class="feed-item">
        <div class="feed-head">
          <span class="feed-title">${esc(selectedAgent.alias)} — ${esc(selectedAgent.title)}</span>
          ${statusPill(selectedAgent.status)}
        </div>
        <div style="margin:6px 0;"><strong>Tâche :</strong> ${esc(selectedAgent.task || 'Aucune tâche active')}</div>
        <div style="margin:6px 0;color:var(--dg-muted);"><strong>Dernière synthèse :</strong> ${esc(
          selectedAgent.summary || 'Aucune synthèse enregistrée.',
        )}</div>
        <div class="gate-actions" style="margin-top:10px;">
          ${
            canMessage
              ? `<button class="btn btn-primary btn-sm" id="btn-summon-agent">Solliciter devilgate-${esc(
                  selectedAgent.id,
                )} dans le chat</button>`
              : ''
          }
          ${
            canUpdateContext
              ? `<button class="btn btn-sm" id="btn-attach-agent">Attacher au contexte</button>`
              : ''
          }
        </div>
      </div>
    `;
  }

  const inspectorHtml = `
    <section class="card">
      <div class="tabs">
        <button class="tab-btn ${activeTab === 'handoffs' ? 'active' : ''}" data-tab="handoffs" type="button">Handoffs (${handoffs.length})</button>
        <button class="tab-btn ${activeTab === 'proofs' ? 'active' : ''}" data-tab="proofs" type="button">Preuves Gate 4 (${proofs.length})</button>
        <button class="tab-btn ${activeTab === 'decisions' ? 'active' : ''}" data-tab="decisions" type="button">Décisions (${decisions.length})</button>
        <button class="tab-btn ${activeTab === 'agent' ? 'active' : ''}" data-tab="agent" type="button">Agent ${esc(selectedAgent?.alias || '')}</button>
      </div>
      ${tabBody}
    </section>
  `;

  root.innerHTML = topbarHtml + missionHtml + gatesHtml + agentsHtml + inspectorHtml;

  // Wire events
  root.querySelector('#btn-refresh')?.addEventListener('click', () => {
    void refreshState(snapshot?.active_mission_id ?? undefined);
    setToast('État synchronisé.');
  });

  root.querySelector('#mission-select')?.addEventListener('change', (ev) => {
    const val = (ev.target as HTMLSelectElement).value;
    if (val) void handleSwitchMission(val);
  });

  root.querySelectorAll<HTMLButtonElement>('[data-pole]').forEach((btn) => {
    btn.addEventListener('click', () => {
      poleFilter = btn.dataset.pole || 'all';
      render();
    });
  });

  root.querySelectorAll<HTMLButtonElement>('[data-agent]').forEach((btn) => {
    btn.addEventListener('click', () => {
      selectedAgentId = btn.dataset.agent || 'cto';
      activeTab = 'agent';
      render();
    });
  });

  root.querySelectorAll<HTMLButtonElement>('[data-tab]').forEach((btn) => {
    btn.addEventListener('click', () => {
      activeTab = (btn.dataset.tab as typeof activeTab) || 'handoffs';
      render();
    });
  });

  root.querySelectorAll<HTMLButtonElement>('[data-gate-approve]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const gateId = btn.dataset.gateApprove || 'explicit_go';
      void handleGateDecision(gateId, 'approved', 'Validé par utilisateur dans le Control Panel');
    });
  });

  root.querySelectorAll<HTMLButtonElement>('[data-gate-revise]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const gateId = btn.dataset.gateRevise || 'explicit_go';
      void handleGateDecision(gateId, 'waiting_user', 'Ajustement demandé depuis le Control Panel');
    });
  });

  root.querySelectorAll<HTMLButtonElement>('[data-starter]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const prompt = btn.dataset.starter;
      if (prompt) void sendPromptToChat(prompt);
    });
  });

  root.querySelector('#btn-summon-agent')?.addEventListener('click', () => {
    if (selectedAgent) {
      void sendPromptToChat(
        `Appelle le subagent devilgate-${selectedAgent.id} (${selectedAgent.alias}) pour intervenir sur la mission en cours et mets à jour le DevilGate Control Panel.`,
      );
    }
  });

  root.querySelector('#btn-attach-agent')?.addEventListener('click', () => {
    if (selectedAgent) void attachAgentContext(selectedAgent);
  });
}

// Register handlers BEFORE connect() so no tool result or theme update is missed
app.ontoolinput = () => {
  if (!snapshot) render();
};

app.ontoolresult = (result) => {
  if (result?.structuredContent) {
    snapshot = result.structuredContent as unknown as Snapshot;
    render();
  }
};

app.onhostcontextchanged = (ctx) => {
  if (ctx.theme) applyDocumentTheme(ctx.theme);
  if (ctx.styles?.variables) applyHostStyleVariables(ctx.styles.variables);
};

async function boot(): Promise<void> {
  await app.connect();
  const ctx = app.getHostContext();
  if (ctx?.theme) applyDocumentTheme(ctx.theme);
  if (ctx?.styles?.variables) applyHostStyleVariables(ctx.styles.variables);

  const caps = app.getHostCapabilities() as Record<string, unknown> | undefined;
  canMessage = Boolean(caps?.message);
  canUpdateContext = Boolean(caps?.updateModelContext);

  if (!snapshot) {
    await refreshState();
  } else {
    render();
  }

  if (pollTimer !== null) window.clearInterval(pollTimer);
  pollTimer = window.setInterval(() => {
    void refreshState(snapshot?.active_mission_id ?? undefined);
  }, 4000);
}

void boot();
