# =============================================================================
#  ArchiGuide — Constructeur de rapport
#  Fichier : backend/report_builder.py
#
#  Ce module transforme les résultats bruts renvoyés par advisor_engine.py
#  en un rapport JSON final structuré, lisible et pédagogique.
#
#  Il applique les règles de priorité pour choisir la recommandation principale
#  parmi plusieurs options, calcule le score de complexité, et assemble toutes
#  les sections du rapport.
#
#  Dépendances : translators.py
# =============================================================================

from typing import Any
import translators as tr


# =============================================================================
# PRIORITÉS DE SÉLECTION
# Déterminées par la spécification fonctionnelle d'ArchiGuide.
# Plus l'index est bas, plus la priorité est haute.
# =============================================================================

ARCHITECTURE_PRIORITY: list[str] = [
    "event_driven",
    "microservices",
    "layered",
    "monolithic_modular",
    "client_server",
]

METHODOLOGY_PRIORITY: list[str] = [
    "spiral",
    "scrum",
    "agile",
    "kanban",
    "waterfall",
]

# Pour la base de données, redis est un complément et non une base principale.
DATABASE_PRIORITY: list[str] = [
    "postgresql",
    "mongodb",
    "mysql",
    "sqlite",
    "redis",   # fallback uniquement si aucune autre base n'est disponible
]

# Redis est traité comme complément éventuel
REDIS_IS_COMPLEMENT = True


# =============================================================================
# CALCUL DU SCORE DE COMPLEXITÉ
# =============================================================================

# Barèmes définis par la spécification
COMPLEXITY_SCORES: dict[str, dict[str, int]] = {
    "security_level":    {"low": 5,  "medium": 10, "high": 20},
    "data_sensitivity":  {"low": 5,  "medium": 10, "high": 15},
    "expected_load":     {"low": 5,  "medium": 10, "high": 15},
    "scalability_need":  {"low": 5,  "medium": 10, "high": 15},
    "criticality":       {"low": 5,  "medium": 10, "high": 15},
    "realtime_need":     {"yes": 10, "no": 0},
    "ai_integration":    {"yes": 10, "no": 0},
    "maintenance_level": {"low": 5,  "medium": 10, "high": 15},
}


def calculate_complexity_score(project_data: dict[str, Any]) -> int:
    """Calcule le score de complexité d'un projet sur 100 points.

    Chaque facteur contribue selon le barème défini dans COMPLEXITY_SCORES.

    Args:
        project_data: Dictionnaire des champs d'entrée du projet.

    Returns:
        Score entier entre 0 et 100.
    """
    score = 0
    for field, scale in COMPLEXITY_SCORES.items():
        value = project_data.get(field, "")
        score += scale.get(value, 0)
    # Plafonner à 100 par sécurité
    return min(score, 100)


def get_complexity_level(score: int) -> str:
    """Détermine le niveau de complexité à partir du score.

    Args:
        score: Score de complexité (0–100).

    Returns:
        "simple" | "moderate" | "complex"
    """
    if score <= 35:
        return "simple"
    elif score <= 65:
        return "moderate"
    else:
        return "complex"


# =============================================================================
# SÉLECTION DES RECOMMANDATIONS PRINCIPALES
# =============================================================================

def pick_primary_architecture(codes: list[str]) -> str:
    """Sélectionne l'architecture principale selon l'ordre de priorité.

    Args:
        codes: Liste des codes d'architecture renvoyés par Prolog.

    Returns:
        Code de l'architecture principale, ou "monolithic_modular" par défaut.
    """
    for candidate in ARCHITECTURE_PRIORITY:
        if candidate in codes:
            return candidate
    # Fallback sûr
    return codes[0] if codes else "monolithic_modular"


def pick_primary_methodology(codes: list[str]) -> str:
    """Sélectionne la méthodologie principale selon l'ordre de priorité.

    Args:
        codes: Liste des codes de méthodologie renvoyés par Prolog.

    Returns:
        Code de la méthodologie principale, ou "agile" par défaut.
    """
    for candidate in METHODOLOGY_PRIORITY:
        if candidate in codes:
            return candidate
    return codes[0] if codes else "agile"


def pick_primary_database(codes: list[str]) -> tuple[str, list[str]]:
    """Sélectionne la base de données principale et identifie les compléments.

    Redis est traité comme un complément si une autre base est disponible.

    Args:
        codes: Liste des codes de bases de données renvoyés par Prolog.

    Returns:
        Tuple (base_principale, liste_compléments).
    """
    # Bases candidates sans redis
    non_redis = [c for c in codes if c != "redis"]
    redis_present = "redis" in codes

    # Sélection de la base principale
    primary = None
    for candidate in DATABASE_PRIORITY:
        if candidate in non_redis:
            primary = candidate
            break

    # Si seul redis est disponible, on le prend comme base principale
    if primary is None:
        primary = "redis" if redis_present else "sqlite"
        redis_as_complement = False
    else:
        redis_as_complement = redis_present and REDIS_IS_COMPLEMENT

    complements = ["redis"] if redis_as_complement else []
    return primary, complements


# =============================================================================
# CONSTRUCTION DU RÉSUMÉ PROJET
# =============================================================================

def build_project_summary(
    project_data: dict[str, Any],
    score: int,
    complexity_level: str,
) -> dict:
    """Construit la section project_summary du rapport.

    Args:
        project_data: Champs d'entrée du projet.
        score: Score de complexité calculé.
        complexity_level: Niveau de complexité ("simple" | "moderate" | "complex").

    Returns:
        Dictionnaire structuré pour la section project_summary.
    """
    complexity_info = tr.translate_complexity_level(complexity_level)

    return {
        "project_name": project_data.get("project_name") or "Projet sans nom",
        "project_type": tr.translate_input_value("project_type", project_data.get("project_type", "")),
        "domain": tr.translate_input_value("domain", project_data.get("domain", "")),
        "team_size": tr.translate_input_value("team_size", project_data.get("team_size", "")),
        "experience_level": tr.translate_input_value("experience_level", project_data.get("experience_level", "")),
        "budget": tr.translate_input_value("budget", project_data.get("budget", "")),
        "deadline": tr.translate_input_value("deadline", project_data.get("deadline", "")),
        "security_level": tr.translate_input_value("security_level", project_data.get("security_level", "")),
        "data_sensitivity": tr.translate_input_value("data_sensitivity", project_data.get("data_sensitivity", "")),
        "complexity_score": score,
        "complexity_level": complexity_info["label"],
        "complexity_description": complexity_info["description"],
    }


# =============================================================================
# CONSTRUCTION DE LA SECTION RECOMMANDATIONS
# =============================================================================

def build_recommendations_section(raw_results: dict[str, Any]) -> dict:
    """Construit la section recommendations à partir des résultats bruts Prolog.

    Args:
        raw_results: Dictionnaire renvoyé par advisor_engine.analyze_project().

    Returns:
        Dictionnaire structuré pour la section recommendations.
    """
    # --- Architecture ---
    arch_codes = raw_results.get("architectures", [])
    primary_arch_code = pick_primary_architecture(arch_codes)
    arch_reasons_raw = raw_results.get("architecture_reasons", {}).get(primary_arch_code, [])

    architecture_section = {
        "primary": tr.translate_architecture(primary_arch_code),
        "alternatives": [tr.translate_architecture(c) for c in arch_codes if c != primary_arch_code],
        "reasons": [tr.translate_reason(r) for r in arch_reasons_raw],
    }

    # --- Méthodologie ---
    meth_codes = raw_results.get("methodologies", [])
    primary_meth_code = pick_primary_methodology(meth_codes)
    meth_reasons_raw = raw_results.get("methodology_reasons", {}).get(primary_meth_code, [])

    methodology_section = {
        "primary": tr.translate_methodology(primary_meth_code),
        "alternatives": [tr.translate_methodology(c) for c in meth_codes if c != primary_meth_code],
        "reasons": [tr.translate_reason(r) for r in meth_reasons_raw],
    }

    # --- Base de données ---
    db_codes = raw_results.get("databases", [])
    primary_db_code, db_complements = pick_primary_database(db_codes)

    database_section = {
        "primary": tr.translate_database(primary_db_code),
        "complements": [tr.translate_database(c) for c in db_complements],
        "alternatives": [
            tr.translate_database(c)
            for c in db_codes
            if c != primary_db_code and c not in db_complements
        ],
        "reasons": [],  # Les raisons DB ne sont pas justifiées individuellement par Prolog
    }

    # --- Tests ---
    testing_section = [
        tr.translate_testing(c)
        for c in raw_results.get("testing", [])
    ]

    # --- Déploiement ---
    deployment_section = [
        tr.translate_deployment(c)
        for c in raw_results.get("deployment", [])
    ]

    # --- Bonnes pratiques ---
    practices_section = [
        tr.translate_practice(c)
        for c in raw_results.get("practices", [])
    ]

    return {
        "architecture": architecture_section,
        "methodology": methodology_section,
        "database": database_section,
        "testing": testing_section,
        "deployment": deployment_section,
        "practices": practices_section,
    }


# =============================================================================
# CONSTRUCTION DE LA SECTION RISQUES
# =============================================================================

def build_risks_section(raw_results: dict[str, Any]) -> dict:
    """Construit la section risks à partir des résultats bruts Prolog.

    Args:
        raw_results: Dictionnaire renvoyé par advisor_engine.analyze_project().

    Returns:
        Dictionnaire structuré pour la section risks.
    """
    risk_codes = raw_results.get("risks", [])
    overall_raw = raw_results.get("overall_risk", "medium")
    risk_reasons_map = raw_results.get("risk_reasons", {})

    # Niveau global traduit
    overall_section = tr.translate_overall_risk(overall_raw)

    # Détail des risques individuels
    items = []
    for code in risk_codes:
        risk_info = tr.translate_risk(code)
        reasons_raw = risk_reasons_map.get(code, [])
        items.append({
            "code": risk_info["code"],
            "label": risk_info["label"],
            "description": risk_info["description"],
            "reasons": [tr.translate_reason(r) for r in reasons_raw],
        })

    return {
        "overall": overall_section,
        "items": items,
    }


# =============================================================================
# BONNES PRATIQUES EN TEXTE LIBRE
# =============================================================================

# Messages de bonnes pratiques généraux, complémentaires aux pratiques structurées
GOOD_PRACTICE_MESSAGES: dict[str, list[str]] = {
    "version_control": ["Utiliser Git avec une stratégie de branches claire (ex. GitFlow)."],
    "cicd":            ["Mettre en place un pipeline CI/CD dès le début du projet."],
    "monitoring":      ["Configurer des alertes automatiques en production."],
    "documentation":   ["Maintenir une documentation d'architecture à jour (ex. ADR)."],
    "code_review":     ["Exiger des pull requests et des revues avant tout merge."],
    "backup_strategy": ["Planifier des sauvegardes automatiques et tester régulièrement la restauration."],
    "security_audit":  ["Réaliser un audit de sécurité OWASP avant la mise en production."],
}


def build_good_practices(raw_results: dict[str, Any]) -> list[str]:
    """Construit la liste des conseils de bonnes pratiques en texte libre.

    Args:
        raw_results: Dictionnaire renvoyé par advisor_engine.analyze_project().

    Returns:
        Liste de chaînes de conseils pratiques.
    """
    messages = []
    for practice_code in raw_results.get("practices", []):
        tips = GOOD_PRACTICE_MESSAGES.get(practice_code, [])
        messages.extend(tips)

    # Conseil universel toujours inclus
    if "Utiliser Git avec une stratégie de branches claire (ex. GitFlow)." not in messages:
        messages.append("Mettre en place une stratégie de sauvegarde régulière.")

    messages.append("Prévoir une documentation d'architecture dès le début du projet.")
    messages.append("Planifier des tests d'intégration avant la mise en production.")

    # Dédoublonnage tout en préservant l'ordre
    seen = set()
    unique_messages = []
    for m in messages:
        if m not in seen:
            seen.add(m)
            unique_messages.append(m)

    return unique_messages


# =============================================================================
# CONSTRUCTION DE LA TRACE LOGIQUE
# =============================================================================

def build_logic_trace(raw_results: dict[str, Any]) -> dict:
    """Construit la trace logique (justifications brutes) pour transparence.

    Cette section permet à l'utilisateur (ou au professeur) de comprendre
    quelles conditions Prolog ont déclenché chaque recommandation.

    Args:
        raw_results: Dictionnaire renvoyé par advisor_engine.analyze_project().

    Returns:
        Dictionnaire structuré pour la section logic_trace.
    """
    arch_codes = raw_results.get("architectures", [])
    primary_arch = pick_primary_architecture(arch_codes)

    meth_codes = raw_results.get("methodologies", [])
    primary_meth = pick_primary_methodology(meth_codes)

    return {
        "architectures_detected": arch_codes,
        "methodologies_detected": meth_codes,
        "databases_detected": raw_results.get("databases", []),
        "risks_detected": raw_results.get("risks", []),
        "architecture_reasons": raw_results.get("architecture_reasons", {}).get(primary_arch, []),
        "methodology_reasons": raw_results.get("methodology_reasons", {}).get(primary_meth, []),
        "risk_reasons": raw_results.get("risk_reasons", {}),
    }


# =============================================================================
# ASSEMBLAGE DU RAPPORT FINAL
# =============================================================================

def build_report(
    project_data: dict[str, Any],
    raw_results: dict[str, Any],
) -> dict:
    """Assemble le rapport complet d'ArchiGuide.

    C'est la fonction principale de ce module. Elle coordonne tous les
    constructeurs de sections pour produire le JSON final envoyé au frontend.

    Args:
        project_data: Champs d'entrée du projet (issus du formulaire).
        raw_results: Résultats bruts renvoyés par advisor_engine.analyze_project().

    Returns:
        Rapport JSON structuré complet, prêt à être sérialisé.
    """
    # 1. Score et niveau de complexité
    score = calculate_complexity_score(project_data)
    complexity_level = get_complexity_level(score)

    # 2. Résumé du projet
    project_summary = build_project_summary(project_data, score, complexity_level)

    # 3. Recommandations
    recommendations = build_recommendations_section(raw_results)

    # 4. Risques
    risks = build_risks_section(raw_results)

    # 5. Bonnes pratiques en texte libre
    good_practices = build_good_practices(raw_results)

    # 6. Trace logique (transparence pédagogique)
    logic_trace = build_logic_trace(raw_results)

    return {
        "project_summary": project_summary,
        "recommendations": recommendations,
        "risks": risks,
        "good_practices": good_practices,
        "logic_trace": logic_trace,
    }