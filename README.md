# School Management System

Application de gestion scolaire en ligne de commande, développée en Python avec SQLite. Elle permet de gérer les élèves, les enseignants, les matières, les notes et les absences, avec des menus adaptés au rôle de l'utilisateur (administrateur, enseignant, élève).

## Fonctionnalités

- **Gestion des élèves** : ajout, modification, suppression et consultation des dossiers
- **Gestion des enseignants** : administration des comptes et des informations
- **Gestion des matières** : création et attribution des matières enseignées
- **Gestion des notes** : saisie et suivi par élève et par matière
- **Gestion des absences** : enregistrement et suivi de l'assiduité
- **Authentification par rôle** : accès différencié (administrateur, enseignant, élève)
- **Génération de matricules** : identifiants uniques attribués automatiquement
- **Journalisation** : suivi des actions et des erreurs via des logs

## Stack technique

| Composant       | Technologie             |
|-----------------|-------------------------|
| Langage         | Python 3.12+            |
| Base de données | SQLite                  |
| Interface       | CLI (ligne de commande) |

## Architecture

Architecture en couches inspirée du pattern MVC :

- `models/` : entités (Élève, Enseignant, Matière, Notes, Absences, Utilisateur)
- `services/` : logique métier et opérations CRUD
- `confige/` : menus et navigation selon le rôle
- `database/` : connexion à la base SQLite
- `utils/` : fonctions transverses (matricules, logs, gestion des choix)
- `main.py` : point d'entrée

## Installation

Prérequis : Python 3.12 ou supérieur.

```bash
git clone https://github.com/Dem225/school-management.git
cd school-management

# Optionnel : environnement virtuel
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows

python main.py
```

La base SQLite est créée automatiquement au premier lancement.

## Utilisation

Au lancement, l'utilisateur s'authentifie puis accède au menu de son rôle :

- **Administrateur** : gestion complète des élèves, enseignants, matières, notes et absences
- **Enseignant** : gestion des notes et des absences de ses élèves
- **Élève** : consultation de ses notes et de ses absences

## Roadmap

- [ ] Interface graphique
- [ ] Export des bulletins en PDF
- [ ] Statistiques et tableaux de bord
- [ ] Migration vers PostgreSQL / MySQL

## Auteur

**Zebi Lobognon Manasse Wilfreid**, développeur Python certifié NaN
GitHub : [@Dem225](https://github.com/Dem225)
