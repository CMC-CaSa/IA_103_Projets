# Supports stagiaires

Des fichiers Python courts, pour passer du code de cours au code attendu en entreprise.
Chaque fichier explique une notion avec un schéma, un exemple qui tourne, un exercice qui se
vérifie tout seul et une question d'entretien. Une carte PDF d'une page résume chaque notion.

## Comment travailler

1. Lis la carte PDF : une page avec le schéma, l'exemple et le vocabulaire.
2. Lance le fichier Python du même nom et compare le résultat avec le code.
3. Complète la fonction marquée **À TOI**, puis relance : le fichier te dit si c'est réussi.
4. Réponds à voix haute à la question d'entretien.

Depuis ce dossier :

```bash
python support_stagiaire_001_du_notebook_au_script.py
```

Python 3.8 ou plus récent, sans rien installer. Aucun compte ni clé d'API.

## Le parcours complet

Les 20 supports sont répartis dans les dépôts de l'organisation. Suis les numéros.

| N° | Thème | Notion | Où |
|---|---|---|---|
| 001 | Bases pro | Fonctions, types, chemins, `main()` | [Carte PDF](support_stagiaire_001_du_notebook_au_script.pdf) et [exercice Python](support_stagiaire_001_du_notebook_au_script.py) |
| 002 | Bases pro | Exceptions, nouvelles tentatives, logs | [Carte PDF](support_stagiaire_002_erreurs_et_logs.pdf) et [exercice Python](support_stagiaire_002_erreurs_et_logs.py) |
| 003 | Bases pro | Tests, pytest, TDD | [Carte PDF](support_stagiaire_003_tests.pdf) et [exercice Python](support_stagiaire_003_tests.py) |
| 004 | Bases pro | Git, secrets, données personnelles | [Carte PDF](support_stagiaire_004_avant_de_publier.pdf) et [exercice Python](support_stagiaire_004_avant_de_publier.py) |
| 005 | Data et ML | Nettoyer avec pandas | [data-science-labs](https://github.com/CMC-CaSa/data-science-labs) |
| 006 | Data et ML | Pipeline, fuite de données | [data-science-labs](https://github.com/CMC-CaSa/data-science-labs) |
| 007 | Data et ML | Précision, rappel, seuil, coût | [data-science-labs](https://github.com/CMC-CaSa/data-science-labs) |
| 008 | MLOps | Registre de modèles, mise en production, retour arrière | [data-science-labs](https://github.com/CMC-CaSa/data-science-labs) |
| 009 | MLOps | Surveillance, dérive (PSI) | [data-science-labs](https://github.com/CMC-CaSa/data-science-labs) |
| 010 | NLP | Tokens, négation, mots entiers | [nlp-applications](https://github.com/CMC-CaSa/nlp-applications) |
| 011 | NLP | RAG sans bibliothèque | [nlp-applications](https://github.com/CMC-CaSa/nlp-applications) |
| 012 | NLP | API sécurisée, codes HTTP | [nlp-applications](https://github.com/CMC-CaSa/nlp-applications) |
| 013 | LLM | LoRA expliqué avec une matrice | [llm-engineering-projects](https://github.com/CMC-CaSa/llm-engineering-projects) |
| 014 | LLM | Comparer deux modèles équitablement | [llm-engineering-projects](https://github.com/CMC-CaSa/llm-engineering-projects) |
| 015 | LLMOps | Prompts versionnés, budget, cache, contrôles | [llm-engineering-projects](https://github.com/CMC-CaSa/llm-engineering-projects) |
| 016 | Big Data | MapReduce, shuffle, data skew | [big-data-engineering](https://github.com/CMC-CaSa/big-data-engineering) |
| 017 | Big Data | Kafka, offsets, idempotence | [big-data-engineering](https://github.com/CMC-CaSa/big-data-engineering) |
| 018 | Big Data | ETL relançable, bronze / argent / or | [big-data-engineering](https://github.com/CMC-CaSa/big-data-engineering) |
| 019 | Industrie | Maintenance prédictive : capteurs, coût des pannes | [big-data-engineering](https://github.com/CMC-CaSa/big-data-engineering) |
| 020 | Industrie | Tri des réclamations clients : NLP et humain | [nlp-applications](https://github.com/CMC-CaSa/nlp-applications) |

Les exemples sont volontairement petits, et les données sont inventées ou simulées. Ils servent à
comprendre le principe, pas à remplacer les outils cités (Spark, Kafka, MLflow, FastAPI).
