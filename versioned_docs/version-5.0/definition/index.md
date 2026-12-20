---
title: "Définitions"
sidebar_position: 2
---

Voici quelques définitions pour mieux comprendre le lexique de GRR.

### Site
Un site regroupe des domaines, par exemple selon leur localisation géographique. Les sites ne sont disponibles que si le mode multisite est activé (voir [Sites](../administration/structure/sites/index.md)).

### Domaine
Un domaine est un ensemble de ressources.
Il permet de gérer des droits différents et/ou des affichages spécifiques selon les utilisateurs.

### Domaine restreint
Un domaine restreint est un domaine qui, par défaut, n'est pas accessible aux utilisateurs.

### Ressource
Une ressource est un élément qui peut être réservé, par exemple :
- une salle ;
- un véhicule ;
- un équipement ;
- une personne.

### Ressource restreinte
Une ressource restreinte est une ressource dont la réservation est limitée.
Seuls les utilisateurs autorisés (voir [Ressources restreintes](../administration/droits-d-acces/ressources-restreintes/index.md)) peuvent la réserver.

### Type de réservation
Un type de réservation (cours, réunion, formation…) permet de distinguer les réservations par une couleur dans les plannings et dans les statistiques.

### Réservation
Une réservation s'applique à une ressource sur une période donnée. Une réservation périodique crée une série de réservations.

### Réservation modérée
Une réservation modérée est une réservation qui nécessite l'approbation d'un gestionnaire avant d'être validée.

### Demande de réservation
Une demande de réservation est faite par le formulaire de demande de réservation. Elle n'apparaît pas dans le planning tant qu'un gestionnaire ne l'a pas validée.

### Propriétaire
Le propriétaire d'une réservation est la personne qui crée la réservation.

### Bénéficiaire
Le bénéficiaire est la personne pour qui la réservation est effectuée.
Il peut être identique ou différent du propriétaire.

### Login / Identifiant
Le login (ou identifiant) est un nom unique par utilisateur permettant :
- la connexion à GRR ;
- la traçabilité des actions.

Il ne peut pas être modifié.

### Statut utilisateur
Le statut utilisateur définit le rôle global de l'utilisateur dans GRR :
- Visiteur
- Usager
- Gestionnaire des utilisateurs
- Administrateur

### Privilèges utilisateur
En complément de son statut, un utilisateur peut posséder des privilèges sur certains sites, domaines ou ressources, qui lui accordent des droits supplémentaires.

### Groupe
Un groupe rassemble des utilisateurs. Les droits donnés à un groupe s'appliquent à tous ses membres.

### Jeton (API)
Un jeton permet à une application externe d'utiliser l'API REST de GRR au nom d'un utilisateur, avec ses droits.
