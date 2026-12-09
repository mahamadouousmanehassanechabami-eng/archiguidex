from advisor_engine import analyze_project

projet_test = {
    "project_name": "EduMobile Niger",
    "project_type": "mobile",
    "domain": "education",
    "team_size": "small",
    "experience_level": "intermediate",
    "budget": "low",
    "deadline": "short",
    "security_level": "low",
    "data_sensitivity": "low",
    "offline_support": "yes",
    "realtime_need": "no",
    "ai_integration": "no",
    "expected_load": "low",
    "scalability_need": "low",
    "criticality": "low",
    "testing_priority": "medium",
    "maintenance_level": "low",
}

result = analyze_project(projet_test)
import json
print(json.dumps(result, indent=2))