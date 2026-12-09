# Documentation des règles Prolog — ArchiGuide

## Organisation du fichier archiguide.pl

Le fichier est structuré en 12 sections commentées :

1. **Faits dynamiques** — prédicats injectés par Python pour chaque analyse
2. **Nettoyage** — `clear_project_data/0` efface les faits avant chaque analyse
3. **Profils intermédiaires** — agrégats de conditions réutilisés par les règles
4. **Recommandations d'architecture** — `recommend_architecture/1`
5. **Recommandations de méthodologie** — `recommend_methodology/1`
6. **Recommandations de base de données** — `recommend_database/1`
7. **Recommandations de tests** — `recommend_testing/1`
8. **Déploiement** — `recommend_deployment/1`
9. **Bonnes pratiques** — `recommend_practice/1`
10. **Détection des risques** — `risk/1`
11. **Agrégation des risques** — `all_risks/1`, `risk_count/1`, `overall_risk/1`
12. **Justifications** — `architecture_reason/2`, `methodology_reason/2`, `risk_reason/2`

---

## Profils intermédiaires clés

| Profil                    | Conditions                                      |
|---------------------------|-------------------------------------------------|
| `small_team_fast_project` | team_size(small) ∧ deadline(short)              |
| `enterprise_project`      | team_size(large) ∧ experienced ∧ budget(high)   |
| `high_security_context`   | security_level(high) ∨ data_sensitivity(high)   |
| `critical_project`        | criticality(high)                               |
| `high_scalability_context`| scalability_need(high) ∨ expected_load(high)    |
| `realtime_context`        | realtime_need(yes)                              |
| `mobile_offline_context`  | project_type(mobile) ∧ offline_support(yes)     |

---

## Exemples de règles

### Architecture microservices
```prolog
recommend_architecture(microservices) :-
    high_scalability_context,
    ( enterprise_project ; experience_level(experienced) ),
    maintenance_level(high).
```

### Risque de sécurité
```prolog
risk(security_risk) :-
    high_security_context,
    ( experience_level(beginner) ; budget(low) ).
```

### Justification d'architecture
```prolog
architecture_reason(monolithic_modular, small_team) :-
    team_size(small).
```

---

## Flux d'une analyse

1. Python appelle `clear_project_data` → tous les faits dynamiques sont effacés
2. Python injecte les nouveaux faits via `assertz(field(value))`
3. Python interroge `recommend_architecture(X)` → Prolog retourne toutes les solutions
4. Idem pour methodology, database, testing, deployment, practices, risk
5. Python interroge `resolve_overall_risk(Level)` → résultat déterministe
6. Python interroge `architecture_reason(Code, Reason)` pour chaque code détecté
7. `report_builder.py` assemble le rapport final