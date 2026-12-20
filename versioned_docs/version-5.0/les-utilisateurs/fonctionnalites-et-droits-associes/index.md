---
title: "Fonctionnalités et droits associés"
sidebar_position: 3
---

### Les privilèges

Les privilèges d'un utilisateur apparaissent dans la liste des utilisateurs (_Administration > Utilisateurs > Utilisateurs_) sous forme de lettres :

    S : l'utilisateur administre un site
    A : l'utilisateur administre un domaine
    R : l'utilisateur a accès à un domaine restreint
    G : l'utilisateur gère une ressource
    U : l'utilisateur gère les utilisateurs
    E : l'utilisateur reçoit des mails automatiques

Un privilège peut être donné directement à l'utilisateur ou hérité d'un [groupe](../../administration/utilisateurs/groupes/index.md) dont il est membre.

### Table des fonctionnalités selon statut et rôles

|Fonctionnalités|Administrateurs|Administrateurs restreints de sites _(mode multisite)_|Administrateurs restreints de domaines|Gestionnaires de ressources|Gestionnaires des utilisateurs|Usagers|Visiteurs|
|--- |:---: |:---: |:---: |:---: |:---: |:---: |:---: |
|Paramétrage général, calendriers, notifications, apparence, authentification, système|X| | | | | | |
|Actions sur la base de données (sauvegarde, restauration, nettoyage)|X| | | | | | |
|Création, modification, suppression des utilisateurs et des groupes|X| | | |X| | |
|Création, modification, suppression des types de réservation|X| | | | | | |
|Création, modification, suppression des domaines|X|X (6)| | | | | |
|Activation/désactivation d'un type de réservation pour un domaine|X|X (6)|X (4)| | | | |
|Création, modification, suppression des ressources|X|X (6)|X (4)| | | | |
|Gestion des droits (mails automatiques, accès aux domaines restreints, désignation des gestionnaires)|X|X (6)|X (4)| | | | |
|Création, modification, suppression des champs additionnels|X|X (6)|X (4)| | | | |
|Réservations en bloc, suppression par dates|X|X (6)|X (4)| | | | |
|Modération des réservations et validation des demandes de réservation|X|X (6)|X (4)|X (1)| | | |
|Signaler qu'une réservation est en cours d'utilisation|X|X (6)|X (4)|X (1)| | | |
|Rendre temporairement indisponible une ressource|X|X (6)|X (4)|X (1)| | | |
|Création des réservations|X|X|X|X|X|X| |
|Modification, suppression des réservations|X|X|X (4)|X (2)|X (3)|X (3)| |
|Gérer son compte|X|X|X|X|X|X|X (5)|
|Visualisation des réservations|X|X|X|X|X|X|X|
|Utilisation de l'outil « Recherche - Rapports - Statistiques »|X|X|X (5)|X (5)|X (5)|X (5)|X (5)|

    (1) uniquement les ressources gérées par lui-même.
    (2) uniquement ses propres réservations ou bien les réservations sur des ressources gérées par lui-même.
    (3) uniquement ses propres réservations et sur des ressources disponibles.
    (4) uniquement pour les domaines dont il a la charge.
    (5) selon le paramétrage.
    (6) uniquement pour les sites dont il a la charge.

Pour vérifier qui dispose de droits sur un domaine ou une ressource, les administrateurs disposent dans les plannings d'une vue des droits (administrateurs du domaine, gestionnaires, utilisateurs avertis par mail, utilisateurs autorisés).
