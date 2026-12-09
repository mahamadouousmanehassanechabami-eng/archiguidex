# Contrat d'API — ArchiGuide

## Base URL

```
http://localhost:5000/api
```

---

## GET /api/health

Vérifie que le backend est opérationnel.

**Réponse 200 :**
```json
{
  "status": "ok",
  "message": "ArchiGuide backend opérationnel",
  "version": "1.0.0"
}
```

---

## GET /api/scenarios

Retourne les scénarios de démonstration prédéfinis.

**Réponse 200 :**
```json
{
  "scenarios": [
    {
      "id": "edu_mobile_niger",
      "label": "Application mobile éducative (Niger)",
      "description": "...",
      "data": { ... }
    }
  ]
}
```

---

## POST /api/analyze

Analyse un projet et retourne le rapport complet.

### Corps de la requête

```json
{
  "project_name":      "MonProjet",
  "project_type":      "web | mobile | desktop | api | saas",
  "domain":            "education | finance | health | ecommerce | administration | other",
  "team_size":         "small | medium | large",
  "experience_level":  "beginner | intermediate | experienced",
  "budget":            "low | medium | high",
  "deadline":          "short | medium | long",
  "security_level":    "low | medium | high",
  "data_sensitivity":  "low | medium | high",
  "offline_support":   "yes | no",
  "realtime_need":     "yes | no",
  "ai_integration":    "yes | no",
  "expected_load":     "low | medium | high",
  "scalability_need":  "low | medium | high",
  "criticality":       "low | medium | high",
  "testing_priority":  "low | medium | high",
  "maintenance_level": "low | medium | high"
}
```

### Réponse 200

```json
{
  "project_summary": {
    "project_name": "MonProjet",
    "project_type": "Application web",
    "domain": "Éducation",
    "team_size": "Petite équipe (1–3)",
    "experience_level": "Intermédiaire",
    "budget": "Faible",
    "deadline": "Court (< 3 mois)",
    "security_level": "Faible",
    "data_sensitivity": "Faible",
    "complexity_score": 35,
    "complexity_level": "Simple",
    "complexity_description": "..."
  },
  "recommendations": {
    "architecture": {
      "primary": { "code": "monolithic_modular", "label": "Monolithe modulaire", "description": "..." },
      "alternatives": [],
      "reasons": ["Équipe réduite", "Budget limité"]
    },
    "methodology": {
      "primary": { "code": "agile", "label": "Agile", "description": "..." },
      "alternatives": [],
      "reasons": ["Délai de livraison court"]
    },
    "database": {
      "primary": { "code": "sqlite", "label": "SQLite", "description": "..." },
      "complements": [],
      "alternatives": []
    },
    "testing": [
      { "code": "unit_integration_tests", "label": "Tests unitaires et d'intégration", "description": "..." }
    ],
    "deployment": [
      { "code": "simple_hosting", "label": "Hébergement simple", "description": "..." }
    ],
    "practices": [
      { "code": "version_control", "label": "Gestion de version", "description": "..." }
    ]
  },
  "risks": {
    "overall": { "code": "low", "label": "Faible", "description": "..." },
    "items": [
      {
        "code": "delay_risk",
        "label": "Risque de retard",
        "description": "...",
        "reasons": ["Délai de livraison court", "Équipe réduite"]
      }
    ]
  },
  "good_practices": [
    "Utiliser Git avec une stratégie de branches claire.",
    "Prévoir une documentation d'architecture dès le début."
  ],
  "logic_trace": {
    "architectures_detected": ["monolithic_modular"],
    "methodologies_detected": ["agile"],
    "databases_detected": ["sqlite"],
    "risks_detected": ["delay_risk"],
    "architecture_reasons": ["small_team", "low_budget"],
    "methodology_reasons": ["short_deadline"],
    "risk_reasons": { "delay_risk": ["short_deadline", "small_team"] }
  }
}
```

### Réponse 400

```json
{ "error": "Champs manquants : project_type, domain" }
```

### Réponse 500

```json
{ "error": "Erreur interne du moteur d'analyse.", "detail": "..." }
```