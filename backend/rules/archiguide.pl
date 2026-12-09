% =============================================================================
%  ArchiGuide — Moteur Expert Prolog
%  Fichier : backend/rules/archiguide.pl
%
%  Ce fichier constitue le cœur logique d'ArchiGuide.
%  Il contient toutes les règles de décision qui permettent de recommander
%  une architecture, une méthodologie, une base de données, des tests,
%  un déploiement, des pratiques et d'évaluer les risques d'un projet.
%
%  Organisation :
%    1. Déclarations dynamiques
%    2. Nettoyage des faits
%    3. Profils intermédiaires
%    4. Recommandations d'architecture
%    5. Recommandations de méthodologie
%    6. Recommandations de base de données
%    7. Recommandations de tests
%    8. Recommandations de déploiement
%    9. Bonnes pratiques
%   10. Détection des risques
%   11. Agrégation et niveau de risque global
%   12. Justifications
% =============================================================================


% =============================================================================
% SECTION 1 — FAITS DYNAMIQUES
% Ces prédicats sont injectés par Python pour chaque analyse.
% =============================================================================

:- dynamic project_type/1.
:- dynamic domain/1.
:- dynamic team_size/1.
:- dynamic experience_level/1.
:- dynamic budget/1.
:- dynamic deadline/1.
:- dynamic security_level/1.
:- dynamic data_sensitivity/1.
:- dynamic offline_support/1.
:- dynamic realtime_need/1.
:- dynamic ai_integration/1.
:- dynamic expected_load/1.
:- dynamic scalability_need/1.
:- dynamic criticality/1.
:- dynamic testing_priority/1.
:- dynamic maintenance_level/1.


% =============================================================================
% SECTION 2 — NETTOYAGE DES FAITS
% Appelé avant chaque nouvelle analyse pour réinitialiser l'état.
% =============================================================================

clear_project_data :-
    retractall(project_type(_)),
    retractall(domain(_)),
    retractall(team_size(_)),
    retractall(experience_level(_)),
    retractall(budget(_)),
    retractall(deadline(_)),
    retractall(security_level(_)),
    retractall(data_sensitivity(_)),
    retractall(offline_support(_)),
    retractall(realtime_need(_)),
    retractall(ai_integration(_)),
    retractall(expected_load(_)),
    retractall(scalability_need(_)),
    retractall(criticality(_)),
    retractall(testing_priority(_)),
    retractall(maintenance_level(_)).


% =============================================================================
% SECTION 3 — PROFILS INTERMÉDIAIRES
% Ces profils agrègent plusieurs faits pour simplifier les règles suivantes.
% =============================================================================

% Petite équipe avec livraison rapide
small_team_fast_project :-
    team_size(small),
    deadline(short).

% Projet contraint en ressources (budget + équipe + délai)
resource_constrained_project :-
    budget(low),
    ( team_size(small) ; deadline(short) ).

% Projet entreprise : grande équipe, expérimentée, budget et délai suffisants
enterprise_project :-
    team_size(large),
    experience_level(experienced),
    budget(high).

% Contexte haute sécurité
high_security_context :-
    ( security_level(high) ; data_sensitivity(high) ).

% Projet critique : défaillance non acceptable
critical_project :-
    criticality(high).

% Contexte forte scalabilité
high_scalability_context :-
    ( scalability_need(high) ; expected_load(high) ).

% Projet nécessitant du temps réel
realtime_context :-
    realtime_need(yes).

% Application mobile avec besoin hors-ligne
mobile_offline_context :-
    project_type(mobile),
    offline_support(yes).

% Projet web standard (sans contraintes majeures)
standard_web_project :-
    project_type(web),
    \+ high_security_context,
    \+ high_scalability_context,
    \+ realtime_context.

% Projet simple : peu de contraintes
simple_project :-
    \+ high_security_context,
    \+ high_scalability_context,
    \+ critical_project,
    \+ realtime_context,
    \+ resource_constrained_project,
    \+ enterprise_project.

% Projet modéré
moderate_project :-
    \+ simple_project,
    \+ enterprise_project,
    \+ critical_project.

% Projet complexe : plusieurs contraintes fortes
complex_project :-
    ( enterprise_project ; critical_project ; high_security_context ),
    high_scalability_context.

% Pression calendaire : délai serré
schedule_pressure :-
    deadline(short),
    ( team_size(small) ; experience_level(beginner) ).

% Pression architecturale : forts besoins techniques
architecture_pressure :-
    ( high_scalability_context ; realtime_context ; ai_integration(yes) ).


% =============================================================================
% SECTION 4 — RECOMMANDATIONS D'ARCHITECTURE
% recommend_architecture(Code) réussit pour chaque architecture pertinente.
% =============================================================================

% Monolithe modulaire : petite équipe, délai court, budget faible
recommend_architecture(monolithic_modular) :-
    ( resource_constrained_project ; small_team_fast_project ),
    \+ high_scalability_context,
    \+ realtime_context.

% Architecture en couches (layered) : projets web structurés sans forte scalabilité
recommend_architecture(layered) :-
    ( project_type(web) ; project_type(api) ),
    \+ high_scalability_context,
    experience_level(intermediate).

% Architecture en couches pour les projets critiques structurés
recommend_architecture(layered) :-
    critical_project,
    \+ high_scalability_context,
    \+ enterprise_project.

% Client-serveur : bureau, API simple, projet simple
recommend_architecture(client_server) :-
    ( project_type(desktop) ; project_type(api) ),
    \+ high_scalability_context,
    \+ enterprise_project.

% Client-serveur : mobile simple sans offline complexe
recommend_architecture(client_server) :-
    project_type(mobile),
    offline_support(no),
    \+ high_scalability_context.

% Microservices : haute scalabilité, grande équipe expérimentée, forte maintenance
recommend_architecture(microservices) :-
    high_scalability_context,
    ( enterprise_project ; experience_level(experienced) ),
    maintenance_level(high).

% Microservices : SaaS avec forte charge
recommend_architecture(microservices) :-
    project_type(saas),
    expected_load(high),
    scalability_need(high).

% Event-driven : temps réel, événementiel, forte charge
recommend_architecture(event_driven) :-
    realtime_context,
    ( expected_load(high) ; expected_load(medium) ).

% Event-driven : forte charge avec scalabilité
recommend_architecture(event_driven) :-
    high_scalability_context,
    realtime_need(yes).


% =============================================================================
% SECTION 5 — RECOMMANDATIONS DE MÉTHODOLOGIE
% recommend_methodology(Code) réussit pour chaque méthodologie pertinente.
% =============================================================================

% Agile : délai court ou équipe réduite
recommend_methodology(agile) :-
    ( deadline(short) ; team_size(small) ; team_size(medium) ),
    \+ critical_project,
    \+ ( security_level(high), data_sensitivity(high) ).

% Scrum : équipe moyenne ou grande, délai moyen ou long, expérience suffisante
recommend_methodology(scrum) :-
    ( team_size(medium) ; team_size(large) ),
    ( deadline(medium) ; deadline(long) ),
    ( experience_level(intermediate) ; experience_level(experienced) ).

% Kanban : maintenance forte, travail continu, pas de cycles définis
recommend_methodology(kanban) :-
    maintenance_level(high),
    \+ deadline(short).

% Kanban : projet de support ou SaaS en évolution continue
recommend_methodology(kanban) :-
    project_type(saas),
    maintenance_level(medium).

% Spirale : projet critique, haute sécurité, grande équipe expérimentée
recommend_methodology(spiral) :-
    critical_project,
    high_security_context,
    ( enterprise_project ; experience_level(experienced) ).

% Spirale : forte incertitude (IA + criticité)
recommend_methodology(spiral) :-
    ai_integration(yes),
    critical_project.

% Waterfall : équipe expérimentée, besoins stables, délai long
recommend_methodology(waterfall) :-
    experience_level(experienced),
    deadline(long),
    \+ high_scalability_context,
    \+ realtime_context,
    \+ ai_integration(yes).


% =============================================================================
% SECTION 6 — RECOMMANDATIONS DE BASE DE DONNÉES
% recommend_database(Code) réussit pour chaque base de données pertinente.
% =============================================================================

% SQLite : mobile hors-ligne ou petit projet simple
recommend_database(sqlite) :-
    mobile_offline_context.

recommend_database(sqlite) :-
    simple_project,
    ( project_type(desktop) ; project_type(mobile) ).

% MySQL : web classique, e-commerce, domaine sans forte contrainte
recommend_database(mysql) :-
    project_type(web),
    ( domain(ecommerce) ; domain(administration) ; domain(education) ),
    \+ high_security_context,
    \+ high_scalability_context.

% PostgreSQL : données sensibles, criticité, domaine santé/finance
recommend_database(postgresql) :-
    ( data_sensitivity(high) ; criticality(high) ).

recommend_database(postgresql) :-
    ( domain(finance) ; domain(health) ).

% PostgreSQL : projet entreprise structuré
recommend_database(postgresql) :-
    enterprise_project.

% MongoDB : SaaS, scalabilité, données semi-structurées
recommend_database(mongodb) :-
    ( project_type(saas) ; scalability_need(high) ),
    \+ ( domain(finance) ; domain(health) ),
    \+ critical_project.

% MongoDB : projet avec IA et données flexibles
recommend_database(mongodb) :-
    ai_integration(yes),
    \+ high_security_context.

% Redis : cache pour projets temps réel ou forte charge (complément)
recommend_database(redis) :-
    ( realtime_need(yes) ; expected_load(high) ),
    \+ simple_project.


% =============================================================================
% SECTION 7 — RECOMMANDATIONS DE TESTS
% recommend_testing(Code) réussit pour chaque stratégie de test pertinente.
% =============================================================================

% Tests unitaires seuls : priorité faible, projet simple
recommend_testing(unit_tests) :-
    testing_priority(low),
    simple_project.

% Tests unitaires + intégration : cas standard
recommend_testing(unit_integration_tests) :-
    ( testing_priority(medium) ; testing_priority(high) ),
    \+ high_security_context,
    \+ critical_project.

% Tests de sécurité : contexte haute sécurité
recommend_testing(security_tests) :-
    high_security_context.

% Tests de performance : forte charge ou scalabilité
recommend_testing(performance_tests) :-
    ( expected_load(high) ; scalability_need(high) ).

% Stratégie complète : projet critique, haute priorité de tests
recommend_testing(full_test_strategy) :-
    critical_project,
    testing_priority(high).

recommend_testing(full_test_strategy) :-
    enterprise_project,
    ( testing_priority(high) ; high_security_context ).


% =============================================================================
% SECTION 8 — RECOMMANDATIONS DE DÉPLOIEMENT
% recommend_deployment(Code) réussit pour le déploiement adapté.
% =============================================================================

% Hébergement simple : projet petit, budget faible
recommend_deployment(simple_hosting) :-
    resource_constrained_project,
    \+ high_security_context,
    \+ high_scalability_context.

% Cloud standard : projets web/API classiques
recommend_deployment(standard_cloud) :-
    ( project_type(web) ; project_type(api) ; project_type(saas) ),
    \+ high_security_context.

% Cloud sécurisé : haute sécurité, données sensibles, criticité
recommend_deployment(secure_cloud) :-
    ( high_security_context ; critical_project ).


% =============================================================================
% SECTION 9 — BONNES PRATIQUES
% recommend_practice(Code) réussit pour chaque pratique recommandée.
% =============================================================================

% Gestion de version : toujours
recommend_practice(version_control) :- true.

% CI/CD : équipe structurée ou maintenance forte
recommend_practice(cicd) :-
    ( maintenance_level(high) ; enterprise_project ; team_size(large) ).

% Monitoring : forte charge ou criticité
recommend_practice(monitoring) :-
    ( expected_load(high) ; critical_project ; scalability_need(high) ).

% Documentation : grande équipe ou projet complexe
recommend_practice(documentation) :-
    ( enterprise_project ; complex_project ; maintenance_level(high) ).

% Revue de code : equipe moyenne ou grande
recommend_practice(code_review) :-
    ( team_size(medium) ; team_size(large) ).

% Stratégie de sauvegarde : données sensibles ou criticité
recommend_practice(backup_strategy) :-
    ( data_sensitivity(high) ; critical_project ).

% Audit de sécurité : haute sécurité ou domaine sensible
recommend_practice(security_audit) :-
    ( high_security_context ; domain(finance) ; domain(health) ).


% =============================================================================
% SECTION 10 — DÉTECTION DES RISQUES
% risk(Code) réussit pour chaque risque identifié.
% =============================================================================

% Risque de retard : délai serré + contraintes d'équipe
risk(delay_risk) :-
    schedule_pressure.

risk(delay_risk) :-
    deadline(short),
    ( ai_integration(yes) ; high_scalability_context ).

% Risque de sécurité : haute sensibilité sans expérience ou budget faible
risk(security_risk) :-
    high_security_context,
    ( experience_level(beginner) ; budget(low) ).

risk(security_risk) :-
    ( domain(finance) ; domain(health) ),
    \+ high_security_context.

% Risque de scalabilité : forte charge avec petite équipe ou peu d'expérience
risk(scalability_risk) :-
    high_scalability_context,
    ( team_size(small) ; experience_level(beginner) ).

% Risque de maintenance : faible maintenance prévue sur projet complexe
risk(maintenance_risk) :-
    maintenance_level(low),
    ( complex_project ; enterprise_project ; critical_project ).

% Risque de qualité : peu de tests sur projet critique ou sécurisé
risk(quality_risk) :-
    testing_priority(low),
    ( critical_project ; high_security_context ).

risk(quality_risk) :-
    experience_level(beginner),
    ( criticality(high) ; data_sensitivity(high) ).


% =============================================================================
% SECTION 11 — AGRÉGATION DES RISQUES
% =============================================================================

% Collecte tous les risques distincts détectés
all_risks(Risks) :-
    findall(R, risk(R), RawList),
    list_to_set(RawList, Risks).

% Compte le nombre de risques
risk_count(Count) :-
    all_risks(Risks),
    length(Risks, Count).

% Niveau de risque global selon le nombre de risques
% et la présence de facteurs aggravants
overall_risk(low) :-
    risk_count(Count),
    Count =< 1,
    \+ critical_project,
    \+ high_security_context.

overall_risk(medium) :-
    risk_count(Count),
    Count >= 2,
    Count =< 3,
    \+ ( critical_project, high_security_context ).

overall_risk(high) :-
    risk_count(Count),
    Count >= 4.

overall_risk(high) :-
    critical_project,
    high_security_context,
    risk_count(Count),
    Count >= 2.

% Fallback : si aucune règle ne correspond, risque moyen par défaut
overall_risk(medium) :-
    risk_count(Count),
    Count >= 1,
    \+ overall_risk(low),
    \+ overall_risk(high).

% Résolution déterministe du niveau de risque global (prend le premier résultat)
resolve_overall_risk(Level) :-
    ( overall_risk(high) -> Level = high
    ; overall_risk(medium) -> Level = medium
    ; Level = low ).


% =============================================================================
% SECTION 12 — JUSTIFICATIONS
% Ces prédicats expliquent POURQUOI une recommandation a été faite.
% Les reason codes correspondent aux clés dans translators.py.
% =============================================================================

% --- Justifications d'architecture ---

architecture_reason(monolithic_modular, small_team) :-
    team_size(small).
architecture_reason(monolithic_modular, low_budget) :-
    budget(low).
architecture_reason(monolithic_modular, fast_delivery) :-
    deadline(short).
architecture_reason(monolithic_modular, resource_constrained) :-
    resource_constrained_project.

architecture_reason(layered, structured_web_project) :-
    ( project_type(web) ; project_type(api) ).
architecture_reason(layered, intermediate_team) :-
    experience_level(intermediate).
architecture_reason(layered, critical_context) :-
    critical_project.

architecture_reason(client_server, desktop_or_api) :-
    ( project_type(desktop) ; project_type(api) ).
architecture_reason(client_server, simple_mobile) :-
    project_type(mobile), offline_support(no).

architecture_reason(microservices, high_scalability) :-
    high_scalability_context.
architecture_reason(microservices, enterprise_team) :-
    enterprise_project.
architecture_reason(microservices, strong_maintenance_need) :-
    maintenance_level(high).
architecture_reason(microservices, high_load) :-
    expected_load(high).

architecture_reason(event_driven, realtime_required) :-
    realtime_context.
architecture_reason(event_driven, high_load) :-
    expected_load(high).
architecture_reason(event_driven, high_scalability) :-
    high_scalability_context.


% --- Justifications de méthodologie ---

methodology_reason(agile, short_deadline) :-
    deadline(short).
methodology_reason(agile, small_or_medium_team) :-
    ( team_size(small) ; team_size(medium) ).

methodology_reason(scrum, structured_team) :-
    ( team_size(medium) ; team_size(large) ).
methodology_reason(scrum, sufficient_experience) :-
    ( experience_level(intermediate) ; experience_level(experienced) ).

methodology_reason(kanban, strong_maintenance_need) :-
    maintenance_level(high).
methodology_reason(kanban, continuous_saas) :-
    project_type(saas).

methodology_reason(spiral, critical_context) :-
    critical_project.
methodology_reason(spiral, high_security) :-
    high_security_context.
methodology_reason(spiral, ai_complexity) :-
    ai_integration(yes).

methodology_reason(waterfall, experienced_team) :-
    experience_level(experienced).
methodology_reason(waterfall, long_deadline) :-
    deadline(long).


% --- Justifications des risques ---

risk_reason(delay_risk, short_deadline) :-
    deadline(short).
risk_reason(delay_risk, small_team) :-
    team_size(small).
risk_reason(delay_risk, low_experience) :-
    experience_level(beginner).
risk_reason(delay_risk, ai_complexity) :-
    ai_integration(yes).

risk_reason(security_risk, high_security) :-
    security_level(high).
risk_reason(security_risk, sensitive_data) :-
    data_sensitivity(high).
risk_reason(security_risk, low_experience) :-
    experience_level(beginner).
risk_reason(security_risk, low_budget) :-
    budget(low).
risk_reason(security_risk, sensitive_domain) :-
    ( domain(finance) ; domain(health) ).

risk_reason(scalability_risk, high_scalability) :-
    high_scalability_context.
risk_reason(scalability_risk, small_team) :-
    team_size(small).
risk_reason(scalability_risk, low_experience) :-
    experience_level(beginner).

risk_reason(maintenance_risk, low_maintenance_plan) :-
    maintenance_level(low).
risk_reason(maintenance_risk, complex_project) :-
    complex_project.
risk_reason(maintenance_risk, critical_context) :-
    critical_project.

risk_reason(quality_risk, low_testing_priority) :-
    testing_priority(low).
risk_reason(quality_risk, critical_context) :-
    critical_project.
risk_reason(quality_risk, high_security) :-
    high_security_context.
risk_reason(quality_risk, low_experience) :-
    experience_level(beginner).