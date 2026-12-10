# =============================================================================
#  ArchiGuide — Serveur Flask
#  Fichier : backend/app.py
#
#  Point d'entrée principal du backend ArchiGuide.
#  Expose trois routes REST :
#    GET  /api/health     → vérification que le serveur tourne
#    GET  /api/scenarios  → liste des scénarios de démonstration
#    POST /api/analyze    → analyse d'un projet et retour du rapport
#
#  Dépendances : Flask, Flask-CORS, advisor_engine, report_builder, scenarios
# =============================================================================

import logging
from flask import Flask, request, jsonify
from flask_cors import CORS

import advisor_engine
import report_builder
import scenarios as sc

# ---------------------------------------------------------------------------
# Configuration de l'application
# ---------------------------------------------------------------------------

app = Flask(__name__)
CORS(app, origins=[
    "https://archiguidex-frontend.vercel.app",  # ton site en ligne
    "http://localhost:8080",                    # ton test en local
    "http://127.0.0.1:8080",                    # idem, autre écriture
]) # Autorise les requêtes cross-origin (frontend sur port différent)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# ROUTE : GET /api/health
# ---------------------------------------------------------------------------

@app.route("/api/health", methods=["GET"])
def health():
    """Vérifie que le serveur est opérationnel.

    Retourne :
        200 { status: "ok", message: "ArchiGuide backend opérationnel" }
    """
    return jsonify({
        "status": "ok",
        "message": "ArchiGuide backend opérationnel",
        "version": "1.0.0",
    }), 200


# ---------------------------------------------------------------------------
# ROUTE : GET /api/scenarios
# ---------------------------------------------------------------------------

@app.route("/api/scenarios", methods=["GET"])
def get_scenarios():
    """Retourne la liste des scénarios de démonstration prédéfinis.

    Ces scénarios permettent à l'utilisateur de tester ArchiGuide
    rapidement sans remplir le formulaire manuellement.

    Retourne :
        200 { scenarios: [...] }
    """
    return jsonify({"scenarios": sc.SCENARIOS}), 200


# ---------------------------------------------------------------------------
# ROUTE : POST /api/analyze
# ---------------------------------------------------------------------------

@app.route("/api/analyze", methods=["POST"])
def analyze():
    """Analyse un projet logiciel et retourne un rapport structuré.

    Corps de la requête (JSON) :
        Dictionnaire des champs du projet (voir spécification).

    Retourne :
        200 : rapport JSON complet
        400 : erreur de validation des champs
        500 : erreur interne du moteur
    """
    # --- Récupération et validation du corps JSON ---
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Corps JSON manquant ou invalide."}), 400

    # --- Validation des champs obligatoires ---
    required_fields = [
        "project_type", "domain", "team_size", "experience_level",
        "budget", "deadline", "security_level", "data_sensitivity",
        "offline_support", "realtime_need", "ai_integration",
        "expected_load", "scalability_need", "criticality",
        "testing_priority", "maintenance_level",
    ]

    missing = [f for f in required_fields if not data.get(f)]
    if missing:
        return jsonify({
            "error": f"Champs manquants : {', '.join(missing)}"
        }), 400

    # --- Analyse via le moteur Prolog ---
    try:
        logger.info(f"Analyse reçue pour : {data.get('project_name', 'sans nom')}")
        raw_results = advisor_engine.analyze_project(data)
        report = report_builder.build_report(data, raw_results)
        return jsonify(report), 200

    except Exception as e:
        logger.error(f"Erreur lors de l'analyse : {e}", exc_info=True)
        return jsonify({
            "error": "Erreur interne du moteur d'analyse.",
            "detail": str(e),
        }), 500


# ---------------------------------------------------------------------------
# POINT D'ENTRÉE
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import os
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))