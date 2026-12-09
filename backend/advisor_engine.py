# =============================================================================
#  ArchiGuide — Moteur de conseil (pont Python ↔ Prolog)
#  Fichier : backend/advisor_engine.py
#
#  Ce module encapsule toute la communication entre Python et SWI-Prolog
#  via la bibliothèque pyswip.
#
#  Fonctionnement général :
#    1. Charger le fichier de règles archiguide.pl au démarrage
#    2. Pour chaque analyse : effacer les anciens faits, injecter les nouveaux
#    3. Lancer les requêtes Prolog pour collecter les recommandations
#    4. Retourner un dictionnaire brut exploitable par report_builder.py
#
#  Dépendances : pyswip, backend/rules/archiguide.pl
# =============================================================================

import os
import logging
from typing import Any

from pyswip import Prolog, Functor, Variable, call

# Configuration du logger pour faciliter le débogage
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# CHEMIN VERS LE FICHIER DE RÈGLES PROLOG
# =============================================================================

# Résolution du chemin absolu depuis l'emplacement de ce fichier
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROLOG_RULES_PATH = os.path.join(_BASE_DIR, "rules", "archiguide.pl")


# =============================================================================
# INITIALISATION DE L'INSTANCE PROLOG
# =============================================================================

# Une seule instance Prolog partagée pour toute l'application
_prolog = Prolog()

def _load_rules() -> None:
    """Charge le fichier de règles Prolog au démarrage.

    Cette fonction est appelée une seule fois à l'import du module.
    Elle vérifie que le fichier existe avant de le charger.

    Raises:
        FileNotFoundError: Si le fichier archiguide.pl est introuvable.
        Exception: Si le chargement Prolog échoue.
    """
    if not os.path.exists(PROLOG_RULES_PATH):
        raise FileNotFoundError(
            f"Fichier de règles Prolog introuvable : {PROLOG_RULES_PATH}\n"
            "Vérifiez que backend/rules/archiguide.pl existe."
        )
    # Échapper les backslashes pour Windows, Prolog attend des slashes
    safe_path = PROLOG_RULES_PATH.replace("\\", "/")
    _prolog.consult(safe_path)
    logger.info(f"Règles Prolog chargées depuis : {safe_path}")

# Chargement automatique au démarrage
_load_rules()


# =============================================================================
# GESTION DES FAITS DYNAMIQUES
# =============================================================================

def clear_project_facts() -> None:
    """Efface tous les faits dynamiques du projet précédent.

    Appelle le prédicat clear_project_data/0 défini dans archiguide.pl,
    qui effectue un retractall sur chaque prédicat dynamique.
    """
    list(_prolog.query("clear_project_data"))
    logger.debug("Faits dynamiques effacés.")


def assert_project_facts(project_data: dict[str, Any]) -> None:
    """Injecte les données du projet comme faits Prolog.

    Chaque champ du dictionnaire project_data devient un fait dynamique
    dans la base de connaissances Prolog. Par exemple :
        project_data["team_size"] = "small"
        → assertz(team_size(small))

    Args:
        project_data: Dictionnaire des champs d'entrée du projet.
                      Les clés doivent correspondre aux prédicats déclarés
                      dans archiguide.pl.
    """
    # Champs à injecter (on ignore project_name, non utilisé par Prolog)
    prolog_fields = [
        "project_type", "domain", "team_size", "experience_level",
        "budget", "deadline", "security_level", "data_sensitivity",
        "offline_support", "realtime_need", "ai_integration",
        "expected_load", "scalability_need", "criticality",
        "testing_priority", "maintenance_level",
    ]

    for field in prolog_fields:
        value = project_data.get(field)
        if value:
            # Construction de la requête assertz(field(value))
            query = f"assertz({field}({value}))"
            list(_prolog.query(query))
            logger.debug(f"Fait injecté : {field}({value})")


# =============================================================================
# REQUÊTES DE RECOMMANDATIONS
# =============================================================================

def _collect_unique(predicate: str) -> list[str]:
    """Collecte tous les résultats uniques d'un prédicat Prolog à 1 argument.

    Cette fonction générique évite la répétition de code pour chaque requête.

    Args:
        predicate: Nom du prédicat Prolog (ex: "recommend_architecture").

    Returns:
        Liste des valeurs retournées, sans doublons, dans l'ordre d'inférence.
    """
    results = []
    seen = set()
    try:
        for solution in _prolog.query(f"{predicate}(X)"):
            value = str(solution["X"])
            if value not in seen:
                seen.add(value)
                results.append(value)
    except Exception as e:
        logger.warning(f"Erreur lors de la requête '{predicate}(X)' : {e}")
    return results


def query_architecture() -> list[str]:
    """Requête les architectures recommandées par Prolog."""
    return _collect_unique("recommend_architecture")


def query_methodology() -> list[str]:
    """Requête les méthodologies recommandées par Prolog."""
    return _collect_unique("recommend_methodology")


def query_database() -> list[str]:
    """Requête les bases de données recommandées par Prolog."""
    return _collect_unique("recommend_database")


def query_testing() -> list[str]:
    """Requête les stratégies de tests recommandées par Prolog."""
    return _collect_unique("recommend_testing")


def query_deployment() -> list[str]:
    """Requête les stratégies de déploiement recommandées par Prolog."""
    return _collect_unique("recommend_deployment")


def query_practices() -> list[str]:
    """Requête les bonnes pratiques recommandées par Prolog."""
    return _collect_unique("recommend_practice")


def query_risks() -> list[str]:
    """Requête les risques détectés par Prolog."""
    return _collect_unique("risk")


def query_overall_risk() -> str:
    """Requête le niveau de risque global via resolve_overall_risk/1.

    Utilise le prédicat déterministe resolve_overall_risk/1 défini dans
    archiguide.pl pour obtenir un seul résultat cohérent.

    Returns:
        "low" | "medium" | "high" — "medium" par défaut en cas d'erreur.
    """
    try:
        solutions = list(_prolog.query("resolve_overall_risk(Level)"))
        if solutions:
            return str(solutions[0]["Level"])
    except Exception as e:
        logger.warning(f"Erreur lors de la requête overall_risk : {e}")
    return "medium"


# =============================================================================
# REQUÊTES DE JUSTIFICATIONS
# =============================================================================

def query_architecture_reasons(architecture_codes: list[str]) -> dict[str, list[str]]:
    """Collecte les justifications pour chaque architecture recommandée.

    Pour chaque code d'architecture, requête architecture_reason(Code, Reason)
    et collecte tous les ReasonCode correspondants.

    Args:
        architecture_codes: Liste des codes d'architecture détectés.

    Returns:
        Dictionnaire {architecture_code: [reason_code, ...]}.
    """
    reasons = {}
    for arch_code in architecture_codes:
        arch_reasons = []
        seen = set()
        try:
            query = f"architecture_reason({arch_code}, Reason)"
            for solution in _prolog.query(query):
                reason = str(solution["Reason"])
                if reason not in seen:
                    seen.add(reason)
                    arch_reasons.append(reason)
        except Exception as e:
            logger.warning(f"Erreur justification architecture '{arch_code}' : {e}")
        reasons[arch_code] = arch_reasons
    return reasons


def query_methodology_reasons(methodology_codes: list[str]) -> dict[str, list[str]]:
    """Collecte les justifications pour chaque méthodologie recommandée.

    Args:
        methodology_codes: Liste des codes de méthodologie détectés.

    Returns:
        Dictionnaire {methodology_code: [reason_code, ...]}.
    """
    reasons = {}
    for meth_code in methodology_codes:
        meth_reasons = []
        seen = set()
        try:
            query = f"methodology_reason({meth_code}, Reason)"
            for solution in _prolog.query(query):
                reason = str(solution["Reason"])
                if reason not in seen:
                    seen.add(reason)
                    meth_reasons.append(reason)
        except Exception as e:
            logger.warning(f"Erreur justification méthodologie '{meth_code}' : {e}")
        reasons[meth_code] = meth_reasons
    return reasons


def query_risk_reasons(risk_codes: list[str]) -> dict[str, list[str]]:
    """Collecte les justifications pour chaque risque détecté.

    Args:
        risk_codes: Liste des codes de risque détectés.

    Returns:
        Dictionnaire {risk_code: [reason_code, ...]}.
    """
    reasons = {}
    for risk_code in risk_codes:
        risk_reasons = []
        seen = set()
        try:
            query = f"risk_reason({risk_code}, Reason)"
            for solution in _prolog.query(query):
                reason = str(solution["Reason"])
                if reason not in seen:
                    seen.add(reason)
                    risk_reasons.append(reason)
        except Exception as e:
            logger.warning(f"Erreur justification risque '{risk_code}' : {e}")
        reasons[risk_code] = risk_reasons
    return reasons


# =============================================================================
# FONCTION PRINCIPALE D'ANALYSE
# =============================================================================

def analyze_project(project_data: dict[str, Any]) -> dict[str, Any]:
    """Analyse un projet logiciel et retourne les recommandations brutes.

    C'est le point d'entrée principal de ce module. Elle orchestre :
      1. Le nettoyage des faits précédents
      2. L'injection des nouvelles données
      3. Toutes les requêtes Prolog
      4. La collecte des justifications

    Le dictionnaire retourné est ensuite passé à report_builder.build_report()
    pour produire le rapport JSON final.

    Args:
        project_data: Dictionnaire des champs d'entrée du projet.
            Champs attendus (tous obligatoires sauf project_name) :
            - project_name     (str, optionnel)
            - project_type     (str) : web | mobile | desktop | api | saas
            - domain           (str) : education | finance | health | ...
            - team_size        (str) : small | medium | large
            - experience_level (str) : beginner | intermediate | experienced
            - budget           (str) : low | medium | high
            - deadline         (str) : short | medium | long
            - security_level   (str) : low | medium | high
            - data_sensitivity (str) : low | medium | high
            - offline_support  (str) : yes | no
            - realtime_need    (str) : yes | no
            - ai_integration   (str) : yes | no
            - expected_load    (str) : low | medium | high
            - scalability_need (str) : low | medium | high
            - criticality      (str) : low | medium | high
            - testing_priority (str) : low | medium | high
            - maintenance_level(str) : low | medium | high

    Returns:
        Dictionnaire brut structuré de la forme :
        {
            "architectures": [...],
            "methodologies": [...],
            "databases": [...],
            "testing": [...],
            "deployment": [...],
            "practices": [...],
            "risks": [...],
            "overall_risk": "medium",
            "architecture_reasons": {"monolithic_modular": ["small_team", ...]},
            "methodology_reasons": {"agile": ["short_deadline", ...]},
            "risk_reasons": {"delay_risk": ["short_deadline", ...]},
        }
    """
    logger.info(f"Analyse du projet : {project_data.get('project_name', 'sans nom')}")

    # --- Étape 1 : Nettoyage des anciens faits ---
    clear_project_facts()

    # --- Étape 2 : Injection des nouveaux faits ---
    assert_project_facts(project_data)

    # --- Étape 3 : Requêtes de recommandations ---
    architectures = query_architecture()
    methodologies = query_methodology()
    databases     = query_database()
    testing       = query_testing()
    deployment    = query_deployment()
    practices     = query_practices()
    risks         = query_risks()
    overall_risk  = query_overall_risk()

    # --- Valeurs par défaut si Prolog ne renvoie rien ---
    # (sécurité : ne jamais renvoyer un rapport vide)
    if not architectures:
        logger.warning("Aucune architecture recommandée — fallback monolithic_modular")
        architectures = ["monolithic_modular"]

    if not methodologies:
        logger.warning("Aucune méthodologie recommandée — fallback agile")
        methodologies = ["agile"]

    if not databases:
        logger.warning("Aucune base de données recommandée — fallback sqlite")
        databases = ["sqlite"]

    if not testing:
        logger.warning("Aucune stratégie de test recommandée — fallback unit_tests")
        testing = ["unit_tests"]

    if not deployment:
        logger.warning("Aucun déploiement recommandé — fallback standard_cloud")
        deployment = ["standard_cloud"]

    if not practices:
        practices = ["version_control"]

    # --- Étape 4 : Collecte des justifications ---
    architecture_reasons = query_architecture_reasons(architectures)
    methodology_reasons  = query_methodology_reasons(methodologies)
    risk_reasons         = query_risk_reasons(risks)

    logger.info(
        f"Analyse terminée — "
        f"arch: {architectures}, meth: {methodologies}, "
        f"db: {databases}, risques: {risks}, global: {overall_risk}"
    )

    return {
        "architectures":        architectures,
        "methodologies":        methodologies,
        "databases":            databases,
        "testing":              testing,
        "deployment":           deployment,
        "practices":            practices,
        "risks":                risks,
        "overall_risk":         overall_risk,
        "architecture_reasons": architecture_reasons,
        "methodology_reasons":  methodology_reasons,
        "risk_reasons":         risk_reasons,
    }