---
title: "Utilisateurs"
sidebar_position: 2
---

Un utilisateur est un compte nominatif permettant de se connecter à GRR.

La liste des utilisateurs indique pour chacun son identifiant, son nom, son statut et ses [privilèges](../../../les-utilisateurs/fonctionnalites-et-droits-associes/index.md). Une **action groupée** permet de rendre actifs, de rendre inactifs ou de supprimer plusieurs utilisateurs à la fois.

### Création des comptes

Il existe plusieurs méthodes pour créer les comptes.

#### a) Ajout manuel
Vous ajoutez les utilisateurs un par un (« Ajouter un utilisateur »).

Avantages : rapide et simple pour quelques utilisateurs ; configuration par utilisateur.
Inconvénient : long pour un grand nombre d'utilisateurs.

#### b) Import d'un fichier
Vous importez un fichier CSV contenant les comptes à créer ou à modifier, au format GRR standard ou eLycée (voir [Importer](../../reservations/importer/index.md)).

Avantage : rapide pour de nombreux utilisateurs, surtout si vous disposez déjà d'une liste.
Inconvénients : manipulation de fichier ; pas de gain pour quelques comptes.

#### c) Demande de création de compte
Les personnes demandent elles-mêmes un compte depuis la page de connexion ; un gestionnaire valide la demande (voir [Demandes](../demandes-de-compte/index.md)).

#### d) Connexions externes
Si vous disposez d'un annuaire ou d'un service d'authentification pris en charge par GRR, les comptes sont créés à la première connexion (voir [Authentification](../../authentification/index.md)).

Avantage : les utilisateurs sont créés automatiquement.
Inconvénient : un statut unique par défaut (sauf correspondances SSO).

### Informations utilisateur

#### Paramètres de base

**Identifiant** : unique, il sert notamment à la connexion. Il ne peut pas être modifié. Les espaces sont interdits.

**Nom** et **Prénom** : identifient l'utilisateur.

**Email** : permet l'envoi des mails automatiques.

**Téléphone mobile** et **Téléphone fixe** _(nouveauté GRR 5)_.

**Statut** : visiteur, usager, gestionnaire des utilisateurs ou administrateur. Voir [Statuts & Rôles](../../../les-utilisateurs/statuts-and-roles/index.md).

**État** : actif / non actif, pour autoriser ou non la connexion. Par défaut, l'utilisateur est actif.

**Authentification** : locale (base GRR) ou externe (SSO, LDAP…). Choisissez « externe » si l'utilisateur se connecte par une connexion externe : vous pouvez ainsi créer son compte avant sa première connexion pour lui donner ses droits.

**Mot de passe** : uniquement en authentification locale. Les [règles des mots de passe](../reglages-des-comptes/index.md) s'affichent et se vérifient pendant la saisie. Si vous laissez les champs vides lors d'une modification, le mot de passe n'est pas changé.

**L'utilisateur doit changer son mot de passe à la prochaine connexion** : uniquement en authentification locale.

**Envoyer à l'utilisateur un mail de création de compte** _(nouveauté GRR 5)_ : prévient l'utilisateur de la création de son compte. Le modèle du mail se personnalise dans [Personnalisation mails](../../notifications/personnalisation-mails/index.md) (« Création compte »).

**Désactiver l'envoi de mail à cet utilisateur** : l'utilisateur ne reçoit plus les notifications de réservation ni le rappel hebdomadaire. Cette option est activée automatiquement lorsqu'il se désinscrit depuis un mail _(nouveauté GRR 5)_ ; décochez-la pour le réinscrire. Voir [Lien de désinscription](../../notifications/personnalisation-mails/index.md#lien-de-désinscription).

**Groupes** : un utilisateur peut faire partie de plusieurs [groupes](../groupes/index.md).

**Commentaire** : visible uniquement par les gestionnaires des utilisateurs et les administrateurs.

#### Paramètres d'affichage

Type d'affichage des listes des domaines et des ressources, site, domaine et ressource par défaut, thème et langue. À la création, l'utilisateur hérite des paramètres d'affichage par défaut du [paramétrage général](../../parametrage-general/index.md).

#### Liste des privilèges de l'utilisateur

En bas de la fiche, la liste des privilèges de l'utilisateur (administration de sites ou de domaines, gestion de ressources, accès restreints, mails automatiques).

### Purge des comptes

Les comptes externes sans privilèges, et éventuellement leurs réservations, peuvent être purgés depuis [Système > Nettoyage BDD](../../systeme/nettoyage-bdd/index.md).
