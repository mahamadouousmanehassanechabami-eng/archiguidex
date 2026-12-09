# =============================================================================
#  ArchiGuide — Traducteurs de codes
#  Fichier : backend/translators.py
#
#  Ce module centralise toutes les traductions de codes en labels et descriptions
#  en français. Il est utilisé par report_builder.py pour construire le rapport
#  final lisible par l'utilisateur.
#
#  Structure : chaque dictionnaire associe un code (str) à un dict contenant :
#    - code    : le code brut (repris pour cohérence)
#    - label   : le nom court affiché dans l'interface
#    - description : une phrase pédagogique expliquant la recommandation
# =============================================================================

from typing import Optional


# =============================================================================
# ARCHITECTURES
# =============================================================================

ARCHITECTURES: dict[str, dict] = {
    "monolithic_modular": {
        "code": "monolithic_modular",
        "label": "Monolithe modulaire",
        "description": (
            "Architecture centralisée organisée en modules internes bien séparés. "
            "Adaptée aux petites équipes, aux budgets limités et aux projets à livrer rapidement."
        ),
    },
    "layered": {
        "code": "layered",
        "label": "Architecture en couches",
        "description": (
            "Séparation claire entre présentation, logique métier et données. "
            "Convient aux projets web structurés et aux systèmes critiques nécessitant de la traçabilité."
        ),
    },
    "client_server": {
        "code": "client_server",
        "label": "Client-serveur",
        "description": (
            "Modèle classique avec séparation entre client et serveur. "
            "Adapté aux applications de bureau, aux API simples et aux projets sans forte scalabilité."
        ),
    },
    "microservices": {
        "code": "microservices",
        "label": "Microservices",
        "description": (
            "Décomposition en services indépendants communicant via des API. "
            "Recommandée pour les systèmes à forte scalabilité, les grandes équipes et les projets SaaS complexes."
        ),
    },
    "event_driven": {
        "code": "event_driven",
        "label": "Architecture événementielle",
        "description": (
            "Les composants communiquent via des événements asynchrones. "
            "Idéale pour les systèmes temps réel, les fortes charges et les besoins de haute disponibilité."
        ),
    },
}


# =============================================================================
# MÉTHODOLOGIES
# =============================================================================

METHODOLOGIES: dict[str, dict] = {
    "agile": {
        "code": "agile",
        "label": "Agile",
        "description": (
            "Approche itérative et incrémentale permettant de s'adapter aux changements. "
            "Adaptée aux petites équipes, aux délais courts et aux projets évolutifs."
        ),
    },
    "scrum": {
        "code": "scrum",
        "label": "Scrum",
        "description": (
            "Cadre Agile structuré en sprints avec des rôles définis (Product Owner, Scrum Master). "
            "Convient aux équipes de taille moyenne à grande avec une expérience suffisante."
        ),
    },
    "kanban": {
        "code": "kanban",
        "label": "Kanban",
        "description": (
            "Méthode de gestion du flux de travail en continu. "
            "Adaptée aux projets de maintenance, aux évolutions continues et aux équipes SaaS."
        ),
    },
    "spiral": {
        "code": "spiral",
        "label": "Modèle en spirale",
        "description": (
            "Modèle itératif centré sur la gestion des risques. "
            "Recommandé pour les projets critiques, à haute sécurité ou intégrant de l'IA."
        ),
    },
    "waterfall": {
        "code": "waterfall",
        "label": "Cascade (Waterfall)",
        "description": (
            "Modèle séquentiel avec des phases bien définies. "
            "Adapté aux projets aux exigences stables, aux équipes expérimentées et aux délais longs."
        ),
    },
}


# =============================================================================
# BASES DE DONNÉES
# =============================================================================

DATABASES: dict[str, dict] = {
    "sqlite": {
        "code": "sqlite",
        "label": "SQLite",
        "description": (
            "Base de données légère embarquée, sans serveur. "
            "Idéale pour les applications mobiles avec fonctionnement hors-ligne et les petits projets."
        ),
    },
    "mysql": {
        "code": "mysql",
        "label": "MySQL",
        "description": (
            "Système de gestion de base de données relationnelle éprouvé. "
            "Convient aux applications web classiques, à l'e-commerce et aux systèmes d'administration."
        ),
    },
    "postgresql": {
        "code": "postgresql",
        "label": "PostgreSQL",
        "description": (
            "Base de données relationnelle avancée avec support des transactions ACID. "
            "Recommandée pour les données sensibles, les systèmes critiques et les domaines finance/santé."
        ),
    },
    "mongodb": {
        "code": "mongodb",
        "label": "MongoDB",
        "description": (
            "Base de données NoSQL orientée documents. "
            "Adaptée aux projets SaaS, aux données semi-structurées et aux besoins de scalabilité horizontale."
        ),
    },
    "redis": {
        "code": "redis",
        "label": "Redis",
        "description": (
            "Base de données en mémoire orientée clé-valeur. "
            "Utilisée comme cache haute performance, gestion de sessions ou broker pour le temps réel."
        ),
    },
}


# =============================================================================
# STRATÉGIES DE TESTS
# =============================================================================

TESTING_STRATEGIES: dict[str, dict] = {
    "unit_tests": {
        "code": "unit_tests",
        "label": "Tests unitaires",
        "description": (
            "Vérification isolée de chaque composant ou fonction. "
            "Suffisant pour les petits projets à faible criticité."
        ),
    },
    "unit_integration_tests": {
        "code": "unit_integration_tests",
        "label": "Tests unitaires et d'intégration",
        "description": (
            "Combinaison de tests unitaires et de tests d'intégration pour sécuriser "
            "la logique métier et les interactions entre composants."
        ),
    },
    "security_tests": {
        "code": "security_tests",
        "label": "Tests de sécurité",
        "description": (
            "Audit et tests de pénétration pour détecter les vulnérabilités. "
            "Indispensables pour les projets à haute sécurité ou données sensibles."
        ),
    },
    "performance_tests": {
        "code": "performance_tests",
        "label": "Tests de performance",
        "description": (
            "Tests de charge et de montée en puissance pour valider la tenue sous stress. "
            "Nécessaires pour les projets à forte charge ou haute scalabilité."
        ),
    },
    "full_test_strategy": {
        "code": "full_test_strategy",
        "label": "Stratégie de tests complète",
        "description": (
            "Combinaison de tests unitaires, d'intégration, de sécurité, de performance "
            "et de tests de régression. Recommandée pour les projets critiques ou enterprise."
        ),
    },
}


# =============================================================================
# STRATÉGIES DE DÉPLOIEMENT
# =============================================================================

DEPLOYMENTS: dict[str, dict] = {
    "simple_hosting": {
        "code": "simple_hosting",
        "label": "Hébergement simple",
        "description": (
            "Déploiement sur un hébergeur partagé ou un VPS basique. "
            "Convient aux petits projets à faible charge et budget limité."
        ),
    },
    "standard_cloud": {
        "code": "standard_cloud",
        "label": "Cloud standard",
        "description": (
            "Déploiement sur une plateforme cloud (AWS, GCP, Azure, Render, Railway). "
            "Adapté aux projets web et API classiques avec une charge modérée."
        ),
    },
    "secure_cloud": {
        "code": "secure_cloud",
        "label": "Cloud sécurisé",
        "description": (
            "Déploiement cloud avec configuration sécurisée, chiffrement des données, "
            "WAF et conformité réglementaire. Requis pour les projets critiques ou à haute sécurité."
        ),
    },
}


# =============================================================================
# BONNES PRATIQUES
# =============================================================================

PRACTICES: dict[str, dict] = {
    "version_control": {
        "code": "version_control",
        "label": "Gestion de version",
        "description": (
            "Utiliser Git pour suivre les modifications, faciliter la collaboration "
            "et permettre le retour en arrière en cas de problème."
        ),
    },
    "cicd": {
        "code": "cicd",
        "label": "Intégration et déploiement continus (CI/CD)",
        "description": (
            "Automatiser les tests et le déploiement à chaque commit. "
            "Réduit les erreurs humaines et accélère la livraison."
        ),
    },
    "monitoring": {
        "code": "monitoring",
        "label": "Monitoring et observabilité",
        "description": (
            "Mettre en place des outils de surveillance (logs, métriques, alertes). "
            "Permet de détecter rapidement les anomalies en production."
        ),
    },
    "documentation": {
        "code": "documentation",
        "label": "Documentation technique",
        "description": (
            "Rédiger et maintenir la documentation d'architecture, des API et des processus. "
            "Indispensable pour les grandes équipes et les projets à longue durée de vie."
        ),
    },
    "code_review": {
        "code": "code_review",
        "label": "Revue de code",
        "description": (
            "Mettre en place un processus de relecture systématique du code par les pairs. "
            "Améliore la qualité, partage les connaissances et réduit les bugs."
        ),
    },
    "backup_strategy": {
        "code": "backup_strategy",
        "label": "Stratégie de sauvegarde",
        "description": (
            "Planifier des sauvegardes régulières et tester les procédures de restauration. "
            "Critique pour les projets manipulant des données sensibles."
        ),
    },
    "security_audit": {
        "code": "security_audit",
        "label": "Audit de sécurité",
        "description": (
            "Réaliser des audits réguliers de sécurité (OWASP, RGPD, tests de pénétration). "
            "Obligatoire pour les domaines finance et santé."
        ),
    },
}


# =============================================================================
# RISQUES
# =============================================================================

RISKS: dict[str, dict] = {
    "delay_risk": {
        "code": "delay_risk",
        "label": "Risque de retard",
        "description": (
            "Le délai de livraison est serré au regard des contraintes du projet. "
            "Un retard est probable si les ressources ou l'expérience sont insuffisantes."
        ),
    },
    "security_risk": {
        "code": "security_risk",
        "label": "Risque de sécurité",
        "description": (
            "Le projet manipule des données sensibles ou opère dans un contexte à haute sécurité, "
            "mais les ressources ou l'expérience peuvent être insuffisantes pour couvrir ce risque."
        ),
    },
    "scalability_risk": {
        "code": "scalability_risk",
        "label": "Risque de scalabilité",
        "description": (
            "Les besoins en montée en charge sont élevés, mais l'équipe ou l'expérience "
            "peut ne pas être en mesure de gérer cette scalabilité correctement."
        ),
    },
    "maintenance_risk": {
        "code": "maintenance_risk",
        "label": "Risque de maintenabilité",
        "description": (
            "Le projet est complexe ou critique, mais peu de ressources sont prévues "
            "pour la maintenance à long terme."
        ),
    },
    "quality_risk": {
        "code": "quality_risk",
        "label": "Risque de qualité",
        "description": (
            "La priorité accordée aux tests est insuffisante au regard de la criticité "
            "ou de la sensibilité des données du projet."
        ),
    },
}


# =============================================================================
# NIVEAUX DE RISQUE GLOBAL
# =============================================================================

OVERALL_RISK_LEVELS: dict[str, dict] = {
    "low": {
        "code": "low",
        "label": "Faible",
        "description": "Le projet présente peu de risques et peut être mené sereinement avec les ressources disponibles.",
    },
    "medium": {
        "code": "medium",
        "label": "Moyen",
        "description": "Le projet présente plusieurs points de vigilance mais reste maîtrisable avec une bonne gestion.",
    },
    "high": {
        "code": "high",
        "label": "Élevé",
        "description": (
            "Le projet présente des risques significatifs qui nécessitent une attention immédiate "
            "et des mesures de mitigation spécifiques."
        ),
    },
}


# =============================================================================
# NIVEAUX DE COMPLEXITÉ
# =============================================================================

COMPLEXITY_LEVELS: dict[str, dict] = {
    "simple": {
        "code": "simple",
        "label": "Simple",
        "description": "Projet de faible complexité technique, accessible à une petite équipe.",
    },
    "moderate": {
        "code": "moderate",
        "label": "Modéré",
        "description": "Projet de complexité intermédiaire nécessitant une bonne organisation.",
    },
    "complex": {
        "code": "complex",
        "label": "Complexe",
        "description": "Projet de haute complexité technique requérant expertise et rigueur méthodologique.",
    },
}


# =============================================================================
# CODES DE JUSTIFICATION (REASON CODES)
# =============================================================================

REASONS: dict[str, str] = {
    # Équipe
    "small_team":           "Équipe réduite",
    "enterprise_team":      "Grande équipe structurée",
    "structured_team":      "Équipe organisée",
    "intermediate_team":    "Équipe de niveau intermédiaire",
    "small_or_medium_team": "Petite ou moyenne équipe",
    # Budget et ressources
    "low_budget":           "Budget limité",
    "resource_constrained": "Projet contraint en ressources",
    # Délai
    "short_deadline":       "Délai de livraison court",
    "long_deadline":        "Délai suffisamment long",
    "fast_delivery":        "Besoin de livraison rapide",
    # Expérience
    "low_experience":       "Niveau d'expérience limité",
    "sufficient_experience":"Expérience suffisante de l'équipe",
    "experienced_team":     "Équipe expérimentée",
    # Scalabilité et charge
    "high_scalability":     "Forte exigence de scalabilité",
    "high_load":            "Charge attendue élevée",
    # Sécurité
    "high_security":        "Niveau de sécurité élevé requis",
    "sensitive_data":       "Données sensibles",
    "sensitive_domain":     "Domaine sensible (finance/santé)",
    # Criticité
    "critical_context":     "Projet critique",
    # Temps réel et offline
    "realtime_required":    "Besoin de traitement en temps réel",
    "offline_first":        "Fonctionnement hors-ligne requis",
    # Maintenance
    "strong_maintenance_need": "Forte exigence de maintenance",
    "low_maintenance_plan": "Plan de maintenance insuffisant",
    # Architecture
    "structured_web_project": "Projet web structuré",
    "desktop_or_api":       "Application bureau ou API",
    "simple_mobile":        "Application mobile simple",
    # Méthodes et complexité
    "complex_project":      "Projet complexe",
    "ai_complexity":        "Intégration d'intelligence artificielle",
    "continuous_saas":      "SaaS en évolution continue",
    # Tests
    "low_testing_priority": "Faible priorité accordée aux tests",
}


# =============================================================================
# TRADUCTION DES VALEURS D'ENTRÉE
# =============================================================================

INPUT_VALUES: dict[str, dict[str, str]] = {
    "project_type": {
        "web":     "Application web",
        "mobile":  "Application mobile",
        "desktop": "Application de bureau",
        "api":     "API / Service backend",
        "saas":    "SaaS",
    },
    "domain": {
        "education":      "Éducation",
        "finance":        "Finance",
        "health":         "Santé",
        "ecommerce":      "E-commerce",
        "administration": "Administration",
        "other":          "Autre",
    },
    "team_size": {
        "small":  "Petite équipe (1–3)",
        "medium": "Équipe moyenne (4–10)",
        "large":  "Grande équipe (10+)",
    },
    "experience_level": {
        "beginner":     "Débutant",
        "intermediate": "Intermédiaire",
        "experienced":  "Expérimenté",
    },
    "budget": {
        "low":    "Faible",
        "medium": "Moyen",
        "high":   "Élevé",
    },
    "deadline": {
        "short":  "Court (< 3 mois)",
        "medium": "Moyen (3–6 mois)",
        "long":   "Long (> 6 mois)",
    },
    "security_level": {
        "low":    "Faible",
        "medium": "Moyen",
        "high":   "Élevé",
    },
    "data_sensitivity": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
    "offline_support": {
        "yes": "Oui",
        "no":  "Non",
    },
    "realtime_need": {
        "yes": "Oui",
        "no":  "Non",
    },
    "ai_integration": {
        "yes": "Oui",
        "no":  "Non",
    },
    "expected_load": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
    "scalability_need": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
    "criticality": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
    "testing_priority": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
    "maintenance_level": {
        "low":    "Faible",
        "medium": "Modérée",
        "high":   "Élevée",
    },
}


# =============================================================================
# FONCTIONS UTILITAIRES DE TRADUCTION
# =============================================================================

def translate_architecture(code: str) -> dict:
    """Traduit un code d'architecture en dict {code, label, description}."""
    return ARCHITECTURES.get(code, _unknown(code))


def translate_methodology(code: str) -> dict:
    """Traduit un code de méthodologie en dict {code, label, description}."""
    return METHODOLOGIES.get(code, _unknown(code))


def translate_database(code: str) -> dict:
    """Traduit un code de base de données en dict {code, label, description}."""
    return DATABASES.get(code, _unknown(code))


def translate_testing(code: str) -> dict:
    """Traduit un code de stratégie de tests en dict {code, label, description}."""
    return TESTING_STRATEGIES.get(code, _unknown(code))


def translate_deployment(code: str) -> dict:
    """Traduit un code de déploiement en dict {code, label, description}."""
    return DEPLOYMENTS.get(code, _unknown(code))


def translate_practice(code: str) -> dict:
    """Traduit un code de bonne pratique en dict {code, label, description}."""
    return PRACTICES.get(code, _unknown(code))


def translate_risk(code: str) -> dict:
    """Traduit un code de risque en dict {code, label, description}."""
    return RISKS.get(code, _unknown(code))


def translate_reason(code: str) -> str:
    """Traduit un reason code en libellé court français."""
    return REASONS.get(code, f"[{code}]")


def translate_input_value(field: str, value: str) -> str:
    """Traduit la valeur d'un champ d'entrée en libellé français.

    Exemple : translate_input_value('team_size', 'small') → 'Petite équipe (1–3)'
    """
    return INPUT_VALUES.get(field, {}).get(value, value)


def translate_complexity_level(level: str) -> dict:
    """Traduit un niveau de complexité en dict {code, label, description}."""
    return COMPLEXITY_LEVELS.get(level, _unknown(level))


def translate_overall_risk(level: str) -> dict:
    """Traduit un niveau de risque global en dict {code, label, description}."""
    return OVERALL_RISK_LEVELS.get(level, _unknown(level))


def _unknown(code: str) -> dict:
    """Valeur par défaut pour un code non reconnu."""
    return {
        "code": code,
        "label": f"[{code}]",
        "description": "Code non reconnu — vérifiez la cohérence entre Prolog et translators.py.",
    }