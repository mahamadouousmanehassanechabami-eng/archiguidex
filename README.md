# ArchiGuideX

**Système expert d'aide à la décision en génie logiciel**

ArchiGuide analyse le profil d'un projet logiciel et recommande une architecture, une méthodologie, une base de données, une stratégie de tests et évalue les risques — grâce à un moteur expert en SWI-Prolog couplé à un backend Python Flask.

---

## Stack technique

| Couche      | Technologie                        |
|-------------|------------------------------------|
| Frontend    | HTML / CSS / JavaScript vanilla    |
| Backend     | Python 3.10+ · Flask · Flask-CORS  |
| Moteur      | SWI-Prolog 9+ · pyswip             |
| Déploiement | Vercel (frontend) · Render (backend)|

---

## Structure du projet

```
archiguide/
├── frontend/
│   ├── index.html          Interface utilisateur
│   ├── style.css           Styles (dark mode, moderne)
│   ├── app.js              Logique JS (formulaire, rapport)
│   └── data/
│       └── scenarios.json  Scénarios de démo (fallback local)
│
├── backend/
│   ├── app.py              Serveur Flask (routes REST)
│   ├── advisor_engine.py   Pont Python ↔ Prolog
│   ├── report_builder.py   Construction du rapport JSON
│   ├── translators.py      Traductions des codes en français
│   ├── scenarios.py        Scénarios de démonstration
│   ├── requirements.txt    Dépendances Python
│   └── rules/
│       └── archiguide.pl   Moteur expert Prolog
│
└── docs/
    ├── conception.md       Architecture et choix techniques
    ├── prolog_rules.md     Documentation des règles Prolog
    ├── api_contract.md     Contrat d'API REST
    └── presentation_notes.md  Notes de soutenance
```

---

## Installation et lancement

### Prérequis

- Python 3.10+
- SWI-Prolog 9+
- pip / venv

### 1. Installer SWI-Prolog (Ubuntu)

```bash
sudo apt install swi-prolog
swipl --version   # doit afficher 9.x
```

### 2. Configurer le backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Lancer le backend

```bash
# Depuis backend/ avec venv activé
python app.py
# → http://localhost:5000
```

### 4. Lancer le frontend

Ouvrir `frontend/index.html` directement dans un navigateur, 
ou lancer un serveur local :

```bash
cd frontend
python3 -m http.server 8080
# → http://localhost:8080
```

---

## Routes API

| Méthode | Route           | Description                        |
|---------|-----------------|------------------------------------|
| GET     | /api/health     | Vérification que le backend tourne |
| GET     | /api/scenarios  | Liste des scénarios de démo        |
| POST    | /api/analyze    | Analyse d'un projet                |

---

## Test rapide du moteur

```bash
cd backend
source venv/bin/activate
python test_engine.py
```

---

## Démo en ligne

- Application : https://archiguidex-frontend.vercel.app
- API (backend) : https://archiguidex.onrender.com/api/health

Le backend est hébergé sur l'offre gratuite de Render : la première requête
peut prendre jusqu'à une minute si le service dormait.

## Auteur

Mahamadou Ousmane Hassane 

Projet académique — Génie Logiciel 
EMIG · École des Mines, de l'Industrie et de la Géologie · Niamey, Niger
