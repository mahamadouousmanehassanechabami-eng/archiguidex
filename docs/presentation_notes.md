# Notes de soutenance — ArchiGuide

## Ce qu'est ArchiGuide

ArchiGuide est un système expert d'aide à la décision en génie logiciel.
Il prend en entrée le profil d'un projet (16 paramètres) et produit un rapport
structuré avec des recommandations justifiées et une analyse des risques.

---

## Questions probables du professeur

**Q : Pourquoi Prolog pour le moteur de règles ?**  
Prolog est un langage de programmation logique naturellement adapté aux systèmes experts.
Les règles sont déclaratives : on dit *ce qui est vrai*, pas *comment le calculer*.
Cela rend la base de connaissances lisible, extensible et auditée facilement.
Un développeur peut ajouter une règle sans modifier le reste du code.

**Q : Comment Python communique avec Prolog ?**  
Via la bibliothèque `pyswip`, qui est un binding Python pour SWI-Prolog.
Elle permet d'appeler des prédicats Prolog depuis Python, d'injecter des faits
avec `assertz` et de lire les résultats comme des dictionnaires Python.

**Q : Qu'est-ce qu'un fait dynamique en Prolog ?**  
Un fait dynamique est un prédicat déclaré avec `:- dynamic` qui peut être
ajouté ou supprimé pendant l'exécution du programme (contrairement aux faits
statiques). Dans ArchiGuide, on injecte les données du projet comme faits
dynamiques avant chaque analyse, puis on les efface après.

**Q : Comment est calculé le score de complexité ?**  
Il est calculé dans `report_builder.py` à partir de 8 facteurs pondérés :
sécurité, sensibilité des données, charge, scalabilité, criticité,
temps réel, IA et maintenance. Le score va de 0 à 100.
0–35 = Simple, 36–65 = Modéré, 66–100 = Complexe.

**Q : Pourquoi Flask et pas Django ?**  
Flask est micro-framework : il fait exactement ce dont on a besoin (routing HTTP)
sans surcharge. Pour une API REST académique avec 3 routes, Flask est le choix
le plus lisible et le plus pédagogique.

**Q : Comment sont choisies les recommandations quand Prolog en renvoie plusieurs ?**  
`report_builder.py` applique un ordre de priorité défini dans la spécification.
Par exemple pour l'architecture : event_driven > microservices > layered >
monolithic_modular > client_server. La première présente dans la liste de Prolog
devient la recommandation principale ; les autres sont les alternatives.

**Q : Comment tester que le moteur fonctionne sans le frontend ?**  
Avec le fichier `test_engine.py` dans `backend/`, qui appelle directement
`advisor_engine.analyze_project()` et affiche le JSON brut.

**Q : Comment ajouter une nouvelle règle de recommandation ?**  
Il suffit d'ajouter une clause dans `archiguide.pl`. Par exemple pour
recommander une nouvelle architecture `serverless` :
```prolog
recommend_architecture(serverless) :-
    project_type(api),
    expected_load(high),
    scalability_need(high).
```
Puis ajouter la traduction dans `translators.py`. C'est tout.

---

## Points forts à mettre en avant

- Séparation claire des responsabilités (4 fichiers Python distincts)
- Moteur logique réel en Prolog (pas du if/else déguisé)
- Justifications traçables (trace logique visible dans l'interface)
- Interface moderne et responsive
- Code commenté et pédagogique
- Scénarios de démonstration prêts à l'emploi