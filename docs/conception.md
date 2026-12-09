# Conception d'ArchiGuide

## 1. Présentation générale

ArchiGuide est un système expert d'aide à la décision en génie logiciel.  
Il combine un frontend web, un backend Python Flask et un moteur logique SWI-Prolog pour analyser le profil d'un projet et produire des recommandations structurées.

---

## 2. Architecture du système

```
[Navigateur]
    │  formulaire JSON
    ▼
[Flask API - app.py]
    │  project_data dict
    ▼
[advisor_engine.py]  ←→  [SWI-Prolog - archiguide.pl]
    │  raw_results dict
    ▼
[report_builder.py]  ←→  [translators.py]
    │  rapport JSON
    ▼
[Navigateur - app.js]
    │  rendu HTML
    ▼
[Utilisateur]
```

---

## 3. Choix techniques

### SWI-Prolog comme moteur de règles
Prolog est naturellement adapté aux systèmes experts : les règles sont déclaratives, lisibles et facilement extensibles. Chaque recommandation est le résultat d'une inférence logique traçable.

### pyswip comme pont Python ↔ Prolog
pyswip permet d'appeler SWI-Prolog depuis Python via l'interface C native. Cela évite la sérialisation JSON entre deux processus et garantit des temps de réponse faibles.

### Flask pour le backend REST
Flask est léger, simple à apprendre et parfaitement adapté à un projet académique démonstratif. Il expose trois routes REST claires.

### Séparation des responsabilités
- `advisor_engine.py` : communication Prolog uniquement
- `report_builder.py` : transformation et assemblage du rapport
- `translators.py` : traductions centralisées
- `app.py` : routing HTTP uniquement

---

## 4. Score de complexité

Le score est calculé à partir de 8 facteurs pondérés (0–100 points) :

| Facteur           | Faible | Moyen | Élevé |
|-------------------|--------|-------|-------|
| Sécurité          | 5      | 10    | 20    |
| Sensibilité données| 5     | 10    | 15    |
| Charge attendue   | 5      | 10    | 15    |
| Scalabilité       | 5      | 10    | 15    |
| Criticité         | 5      | 10    | 15    |
| Temps réel        | 0      | —     | 10    |
| Intégration IA    | 0      | —     | 10    |
| Maintenance       | 5      | 10    | 15    |

Interprétation : 0–35 Simple · 36–65 Modéré · 66–100 Complexe

---

## 5. Priorités de sélection

Quand Prolog retourne plusieurs recommandations, le rapport en sélectionne une principale selon ces priorités :

**Architecture** : event_driven > microservices > layered > monolithic_modular > client_server  
**Méthodologie** : spiral > scrum > agile > kanban > waterfall  
**Base de données** : postgresql > mongodb > mysql > sqlite > redis (redis = complément)S