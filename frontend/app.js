// =============================================================================
//  ArchiGuide -- Logique frontend
//  Fichier : frontend/app.js
//
//  Ce fichier gère :
//    - Le chargement et l'affichage des scénarios de démonstration
//    - La collecte des données du formulaire
//    - L'envoi de la requête POST /api/analyze
//    - Le rendu du rapport JSON dans l'interface
// =============================================================================

// ---------------------------------------------------------------------------
// CONFIGURATION
// ---------------------------------------------------------------------------

const API_BASE = location.hostname === "localhost"
  ? "http://localhost:5000/api"
  : "https://archiguidex.onrender.com/api";

// ---------------------------------------------------------------------------
// UTILITAIRES
// ---------------------------------------------------------------------------

/**
 * Fait défiler la page vers le formulaire d'analyse.
 */
function scrollToForm() {
  document.getElementById("form-section").scrollIntoView({ behavior: "smooth" });
}

/**
 * Affiche ou masque un élément par son id.
 */
function show(id)   { document.getElementById(id)?.classList.remove("hidden"); }
function hide(id)   { document.getElementById(id)?.classList.add("hidden"); }
function toggle(id) { document.getElementById(id)?.classList.toggle("hidden"); }

/**
 * Génère un bloc HTML pour une liste de tags.
 */
function tagsHtml(items, cls = "reason-tag") {
  if (!items || items.length === 0) return "";
  return `<div class="reasons-list">${items.map(t => `<span class="${cls}">${t}</span>`).join("")}</div>`;
}

// ---------------------------------------------------------------------------
// CHARGEMENT DES SCÉNARIOS
// ---------------------------------------------------------------------------

/**
 * Charge et affiche les scénarios de démonstration depuis /api/scenarios.
 * En cas d'erreur réseau, charge depuis le fichier local data/scenarios.json.
 */
async function loadScenarios() {
  try {
    const res = await fetch(`${API_BASE}/scenarios`);
    const json = await res.json();
    renderScenarios(json.scenarios || []);
  } catch (e) {
    // Fallback local si le backend n'est pas démarré
    try {
      const res = await fetch("data/scenarios.json");
      const json = await res.json();
      renderScenarios(json.scenarios || []);
    } catch {
      document.getElementById("scenarios-grid").innerHTML =
        `<p style="color:var(--color-text-dim);font-size:0.85rem;">
          Impossible de charger les scénarios. Vérifiez que le backend est démarré.
        </p>`;
    }
  }
}

/**
 * Construit les cards de scénarios dans la grille.
 * @param {Array} scenarios - Liste de scénarios renvoyée par l'API.
 */
function renderScenarios(scenarios) {
  const grid = document.getElementById("scenarios-grid");
  if (!scenarios.length) {
    grid.innerHTML = `<p style="color:var(--color-text-dim)">Aucun scénario disponible.</p>`;
    return;
  }

  grid.innerHTML = scenarios.map(s => `
    <div class="scenario-card" onclick="loadScenario('${s.id}')" data-id="${s.id}" data-scenario='${JSON.stringify(s.data)}'>
      <h4>${s.label}</h4>
      <p>${s.description}</p>
    </div>
  `).join("");
}

/**
 * Charge un scénario prédéfini dans le formulaire.
 * @param {string} scenarioId - Identifiant du scénario à charger.
 */
function loadScenario(scenarioId) {
  const card = document.querySelector(`.scenario-card[data-id="${scenarioId}"]`);
  if (!card) return;

  const data = JSON.parse(card.dataset.scenario);

  // Remplir les champs select et input
  const selectFields = [
    "project_type", "domain", "team_size", "experience_level",
    "budget", "deadline", "security_level", "data_sensitivity",
    "expected_load", "scalability_need", "criticality",
    "testing_priority", "maintenance_level",
  ];

  document.getElementById("project_name").value = data.project_name || "";

  selectFields.forEach(field => {
    const el = document.getElementById(field);
    if (el && data[field]) el.value = data[field];
  });

  // Remplir les toggles
  ["offline_support", "realtime_need", "ai_integration"].forEach(field => {
    if (data[field]) setToggle(field, data[field]);
  });

  // Highlight la card sélectionnée
  document.querySelectorAll(".scenario-card").forEach(c => c.style.borderColor = "");
  card.style.borderColor = "var(--color-accent)";

  // Scroll vers le formulaire
  setTimeout(() => scrollToForm(), 200);
}

// ---------------------------------------------------------------------------
// GESTION DES TOGGLES OUI/NON
// ---------------------------------------------------------------------------

/**
 * Initialise les groupes de boutons toggle (oui/non).
 * Chaque groupe mémorise la valeur sélectionnée dans un attribut data-selected.
 */
function initToggles() {
  document.querySelectorAll(".toggle-group").forEach(group => {
    group.querySelectorAll(".toggle-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        group.querySelectorAll(".toggle-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        group.dataset.selected = btn.dataset.value;
      });
    });
  });
}

/**
 * Définit programmatiquement la valeur d'un toggle (pour les scénarios).
 * @param {string} groupId - id du groupe toggle.
 * @param {string} value   - "yes" ou "no".
 */
function setToggle(groupId, value) {
  const group = document.getElementById(groupId);
  if (!group) return;
  group.querySelectorAll(".toggle-btn").forEach(btn => {
    btn.classList.toggle("active", btn.dataset.value === value);
  });
  group.dataset.selected = value;
}

/**
 * Lit la valeur sélectionnée d'un toggle.
 * @param {string} groupId - id du groupe toggle.
 * @returns {string|null}
 */
function getToggle(groupId) {
  const group = document.getElementById(groupId);
  return group?.dataset.selected || null;
}

// ---------------------------------------------------------------------------
// COLLECTE ET ENVOI DU FORMULAIRE
// ---------------------------------------------------------------------------

/**
 * Collecte toutes les valeurs du formulaire.
 * @returns {Object} Dictionnaire des champs du projet.
 */
function collectFormData() {
  return {
    project_name:      document.getElementById("project_name").value.trim(),
    project_type:      document.getElementById("project_type").value,
    domain:            document.getElementById("domain").value,
    team_size:         document.getElementById("team_size").value,
    experience_level:  document.getElementById("experience_level").value,
    budget:            document.getElementById("budget").value,
    deadline:          document.getElementById("deadline").value,
    security_level:    document.getElementById("security_level").value,
    data_sensitivity:  document.getElementById("data_sensitivity").value,
    offline_support:   getToggle("offline_support"),
    realtime_need:     getToggle("realtime_need"),
    ai_integration:    getToggle("ai_integration"),
    expected_load:     document.getElementById("expected_load").value,
    scalability_need:  document.getElementById("scalability_need").value,
    criticality:       document.getElementById("criticality").value,
    testing_priority:  document.getElementById("testing_priority").value,
    maintenance_level: document.getElementById("maintenance_level").value,
  };
}

/**
 * Valide les champs obligatoires et retourne les champs manquants.
 * @param {Object} data - Données collectées du formulaire.
 * @returns {string[]} Liste des noms de champs manquants.
 */
function validateForm(data) {
  const required = [
    "project_type", "domain", "team_size", "experience_level",
    "budget", "deadline", "security_level", "data_sensitivity",
    "offline_support", "realtime_need", "ai_integration",
    "expected_load", "scalability_need", "criticality",
    "testing_priority", "maintenance_level",
  ];
  return required.filter(f => !data[f]);
}

/**
 * Soumet le formulaire, appelle /api/analyze et affiche le rapport.
 */
async function submitAnalysis() {
  const data = collectFormData();
  const missing = validateForm(data);

  // Affichage des erreurs de validation
  const errorEl = document.getElementById("form-error");
  if (missing.length > 0) {
    errorEl.textContent = `Veuillez remplir tous les champs obligatoires (${missing.length} manquant(s)).`;
    errorEl.classList.remove("hidden");
    return;
  }
  errorEl.classList.add("hidden");

  // État de chargement
  const btn = document.getElementById("btn-analyze");
  document.getElementById("btn-label").textContent = "Analyse en cours…";
  document.getElementById("btn-spinner").classList.remove("hidden");
  btn.disabled = true;

  try {
    const res = await fetch(`${API_BASE}/analyze`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.error || `Erreur HTTP ${res.status}`);
    }

    const report = await res.json();
    renderReport(report);

    // Scroll vers le rapport
    setTimeout(() => {
      document.getElementById("report-section").scrollIntoView({ behavior: "smooth" });
    }, 100);

  } catch (e) {
    errorEl.textContent = `Erreur : ${e.message}`;
    errorEl.classList.remove("hidden");
  } finally {
    document.getElementById("btn-label").textContent = "Analyser le projet";
    document.getElementById("btn-spinner").classList.add("hidden");
    btn.disabled = false;
  }
}

// ---------------------------------------------------------------------------
// RENDU DU RAPPORT
// ---------------------------------------------------------------------------

/**
 * Orchestre le rendu de toutes les sections du rapport.
 * @param {Object} report - Rapport JSON renvoyé par le backend.
 */
function renderReport(report) {
  show("report-section");

  renderSummary(report.project_summary);
  renderComplexity(report.project_summary);
  renderArchitecture(report.recommendations.architecture);
  renderMethodology(report.recommendations.methodology);
  renderDatabase(report.recommendations.database);
  renderTesting(report.recommendations.testing);
  renderDeployment(report.recommendations.deployment);
  renderPractices(report.recommendations.practices);
  renderRisks(report.risks);
  renderGoodPractices(report.good_practices);
  renderLogicTrace(report.logic_trace);
}

/**
 * Résumé du projet.
 */
function renderSummary(summary) {
  const fields = [
    ["Type",         summary.project_type],
    ["Domaine",      summary.domain],
    ["Équipe",       summary.team_size],
    ["Expérience",   summary.experience_level],
    ["Budget",       summary.budget],
    ["Délai",        summary.deadline],
    ["Sécurité",     summary.security_level],
    ["Données",      summary.data_sensitivity],
  ];

  document.getElementById("report-summary").innerHTML = `
    <h3> Résumé du projet -- ${escHtml(summary.project_name)}</h3>
    <div class="summary-grid">
      ${fields.map(([label, val]) => `
        <div class="summary-item">
          <div class="item-label">${label}</div>
          <div class="item-value">${escHtml(val)}</div>
        </div>
      `).join("")}
    </div>
  `;
}

/**
 * Score et barre de complexité.
 */
function renderComplexity(summary) {
  const score = summary.complexity_score;
  const level = summary.complexity_level;
  const desc  = summary.complexity_description;

  // Détermine la classe CSS selon le niveau
  const cls = score <= 35 ? "simple" : score <= 65 ? "moderate" : "complex";

  document.getElementById("report-complexity").innerHTML = `
    <h3> Score de complexité</h3>
    <div class="complexity-bar-wrap">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.4rem;">
        <strong style="font-size:1.6rem;color:var(--color-text)">${score}<span style="font-size:1rem;color:var(--color-text-dim)">/100</span></strong>
        <span class="risk-global ${cls}" style="margin:0">${level}</span>
      </div>
      <div class="complexity-bar-track">
        <div class="complexity-bar-fill ${cls}" style="width:0%" id="complexity-fill"></div>
      </div>
      <p style="font-size:0.83rem;margin-top:0.3rem;">${escHtml(desc)}</p>
    </div>
  `;

  // Animation de la barre
  setTimeout(() => {
    const fill = document.getElementById("complexity-fill");
    if (fill) fill.style.width = `${score}%`;
  }, 100);
}

/**
 * Section Architecture.
 */
function renderArchitecture(arch) {
  const primary = arch.primary;
  const alts    = arch.alternatives || [];
  const reasons = arch.reasons || [];

  document.getElementById("report-architecture").innerHTML = `
    <h3> Architecture recommandée</h3>
    <div class="rec-primary">
      <div class="rec-label">${escHtml(primary.label)}</div>
      <div class="rec-desc">${escHtml(primary.description)}</div>
    </div>
    ${reasons.length ? `
      <p style="font-size:0.8rem;color:var(--color-text-dim);margin-bottom:0.4rem;">Pourquoi ce choix :</p>
      ${tagsHtml(reasons)}
    ` : ""}
    ${alts.length ? `
      <div class="alt-title">Alternatives identifiées</div>
      <div class="alt-list">${alts.map(a => `<span class="alt-tag">${escHtml(a.label)}</span>`).join("")}</div>
    ` : ""}
  `;
}

/**
 * Section Méthodologie.
 */
function renderMethodology(meth) {
  const primary = meth.primary;
  const alts    = meth.alternatives || [];
  const reasons = meth.reasons || [];

  document.getElementById("report-methodology").innerHTML = `
    <h3> Méthodologie recommandée</h3>
    <div class="rec-primary">
      <div class="rec-label">${escHtml(primary.label)}</div>
      <div class="rec-desc">${escHtml(primary.description)}</div>
    </div>
    ${reasons.length ? `
      <p style="font-size:0.8rem;color:var(--color-text-dim);margin-bottom:0.4rem;">Pourquoi ce choix :</p>
      ${tagsHtml(reasons)}
    ` : ""}
    ${alts.length ? `
      <div class="alt-title">Alternatives identifiées</div>
      <div class="alt-list">${alts.map(a => `<span class="alt-tag">${escHtml(a.label)}</span>`).join("")}</div>
    ` : ""}
  `;
}

/**
 * Section Base de données.
 */
function renderDatabase(db) {
  const primary     = db.primary;
  const complements = db.complements || [];
  const alts        = db.alternatives || [];

  document.getElementById("report-database").innerHTML = `
    <h3> Base de données recommandée</h3>
    <div class="rec-primary">
      <div class="rec-label">${escHtml(primary.label)}</div>
      <div class="rec-desc">${escHtml(primary.description)}</div>
    </div>
    ${complements.length ? `
      <div class="alt-title">Complément recommandé</div>
      <div class="alt-list">${complements.map(c => `<span class="alt-tag">+ ${escHtml(c.label)}</span>`).join("")}</div>
    ` : ""}
    ${alts.length ? `
      <div class="alt-title">Alternatives identifiées</div>
      <div class="alt-list">${alts.map(a => `<span class="alt-tag">${escHtml(a.label)}</span>`).join("")}</div>
    ` : ""}
  `;
}

/**
 * Section Tests.
 */
function renderTesting(testingList) {
  document.getElementById("report-testing").innerHTML = `
    <h3> Stratégie de tests</h3>
    <div class="rec-list">
      ${testingList.map(t => `
        <div class="rec-item">
          <div class="rec-item-label">${escHtml(t.label)}</div>
          <div class="rec-item-desc">${escHtml(t.description)}</div>
        </div>
      `).join("")}
    </div>
  `;
}

/**
 * Section Déploiement.
 */
function renderDeployment(deployList) {
  document.getElementById("report-deployment").innerHTML = `
    <h3> Déploiement recommandé</h3>
    <div class="rec-list">
      ${deployList.map(d => `
        <div class="rec-item">
          <div class="rec-item-label">${escHtml(d.label)}</div>
          <div class="rec-item-desc">${escHtml(d.description)}</div>
        </div>
      `).join("")}
    </div>
  `;
}

/**
 * Section Bonnes pratiques structurées.
 */
function renderPractices(practicesList) {
  document.getElementById("report-practices").innerHTML = `
    <h3> Pratiques recommandées</h3>
    <div class="rec-list">
      ${practicesList.map(p => `
        <div class="rec-item">
          <div class="rec-item-label">${escHtml(p.label)}</div>
          <div class="rec-item-desc">${escHtml(p.description)}</div>
        </div>
      `).join("")}
    </div>
  `;
}

/**
 * Section Risques.
 */
function renderRisks(risks) {
  const overall = risks.overall;
  const items   = risks.items || [];

  const noRiskHtml = items.length === 0
    ? `<p style="color:var(--color-success);font-size:0.88rem;">✓ Aucun risque majeur détecté.</p>`
    : items.map(r => `
        <div class="risk-item">
          <div class="risk-item-label"> ${escHtml(r.label)}</div>
          <div class="risk-item-desc">${escHtml(r.description)}</div>
          ${r.reasons.length ? tagsHtml(r.reasons) : ""}
        </div>
      `).join("");

  document.getElementById("report-risks").innerHTML = `
    <h3> Analyse des risques</h3>
    <div class="risk-global ${overall.code}">${escHtml(overall.label)} -- ${escHtml(overall.description)}</div>
    ${noRiskHtml}
  `;
}

/**
 * Section Conseils pratiques (texte libre).
 */
function renderGoodPractices(practices) {
  document.getElementById("report-good-practices").innerHTML = `
    <h3> Conseils pratiques</h3>
    <ul class="good-practices-list">
      ${practices.map(p => `<li>${escHtml(p)}</li>`).join("")}
    </ul>
  `;
}

/**
 * Section Trace logique (pédagogique, dépliable).
 */
function renderLogicTrace(trace) {
  const body = document.getElementById("trace-body");

  const block = (title, items) => `
    <div class="trace-block">
      <h4>${title}</h4>
      <div class="trace-codes">
        ${items.length
          ? items.map(i => `<span class="trace-code">${escHtml(String(i))}</span>`).join("")
          : `<span style="color:var(--color-text-dim);font-size:0.8rem;">aucun</span>`
        }
      </div>
    </div>
  `;

  // Raisons des risques
  const riskReasonBlocks = Object.entries(trace.risk_reasons || {}).map(([code, reasons]) =>
    block(`Risque : ${code}`, reasons)
  ).join("");

  body.innerHTML = `
    ${block("Architectures détectées", trace.architectures_detected || [])}
    ${block("Méthodologies détectées", trace.methodologies_detected || [])}
    ${block("Bases de données détectées", trace.databases_detected || [])}
    ${block("Risques détectés", trace.risks_detected || [])}
    ${block("Raisons architecture principale", trace.architecture_reasons || [])}
    ${block("Raisons méthodologie principale", trace.methodology_reasons || [])}
    ${riskReasonBlocks}
  `;
}

/**
 * Affiche/masque la trace logique.
 */
function toggleTrace() {
  const body    = document.getElementById("trace-body");
  const chevron = document.getElementById("trace-chevron");
  body.classList.toggle("hidden");
  chevron.classList.toggle("open");
}

/**
 * Remet le formulaire à zéro et masque le rapport.
 */
function resetForm() {
  hide("report-section");
  document.querySelectorAll("select").forEach(s => s.value = "");
  document.getElementById("project_name").value = "";
  document.querySelectorAll(".toggle-btn").forEach(b => {
    b.classList.remove("active");
  });
  document.querySelectorAll(".toggle-group").forEach(g => {
    delete g.dataset.selected;
  });
  document.querySelectorAll(".scenario-card").forEach(c => {
    c.style.borderColor = "";
  });
  scrollToForm();
}

// ---------------------------------------------------------------------------
// SÉCURITÉ : ÉCHAPPEMENT HTML
// ---------------------------------------------------------------------------

/**
 * Échappe les caractères HTML pour éviter les injections XSS.
 * @param {string} str - Chaîne à sécuriser.
 * @returns {string}
 */
function escHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

// ---------------------------------------------------------------------------
// INITIALISATION
// ---------------------------------------------------------------------------

document.addEventListener("DOMContentLoaded", () => {
  initToggles();
  loadScenarios();
});