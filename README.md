# Agenda Intelligent — Études d'ingénieur

Étape 1 : agenda de base pour suivre les dates de partiels, examens et rendus.

## Fonctionnalités (étape 1)

- Ajouter une échéance (matière, type, date, note)
- Voir la liste triée par date, avec le nombre de jours restants
- Supprimer une échéance
- Sauvegarde automatique dans `data/dates.json`

## Déploiement (GitHub + Streamlit Cloud)

1. Crée un nouveau repo GitHub (ex. `agenda-intelligent`)
2. Ajoute les fichiers de ce dossier : `app.py`, `requirements.txt`, `data/dates.json`
3. Va sur [share.streamlit.io](https://share.streamlit.io), connecte ton compte GitHub
4. Sélectionne le repo, indique `app.py` comme fichier principal
5. Déploie — l'app se met à jour automatiquement à chaque commit

## Limite à connaître

Le stockage en JSON dans le repo fonctionne mais n'est **pas persistant sur Streamlit Cloud** :
à chaque redéploiement (nouveau commit), le fichier `data/dates.json` repart avec son contenu
du repo, pas avec les données ajoutées depuis l'app en ligne. Pour un usage perso à l'étape 1,
ça reste suffisant pour tester. On pourra passer à un stockage persistant (ex. base de données
externe gratuite) dans une étape ultérieure si besoin.

## Étapes suivantes

- Étape 2 : upload et gestion de documents de cours
- Étape 3 : génération de fiches par IA
- Étape 4 : recherche sémantique (RAG) sur tes documents
- Étape 5 : finitions (historique, export PDF, etc.)
