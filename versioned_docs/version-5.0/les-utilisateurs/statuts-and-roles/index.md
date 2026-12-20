---
title: "Statuts & Rôles"
sidebar_position: 2
---

Chaque utilisateur possède un statut (visiteur, usager, gestionnaire des utilisateurs ou administrateur). En plus de son statut, l'utilisateur peut avoir des privilèges supplémentaires (gestionnaire de ressource, administrateur de domaine…), attribués individuellement ou par l'intermédiaire d'un [groupe](../../administration/utilisateurs/groupes/index.md).

### a) Les administrateurs

L'administrateur a accès à l'ensemble des fonctionnalités de l'application : il gère les ressources, la base de données et les autres utilisateurs. Il peut tout voir, réserver, modifier ou effacer toutes les réservations. Il a accès à l'ensemble des paramètres de configuration de GRR.

### b) Les administrateurs restreints de sites

Lorsque le mode multisite est activé, il est possible de définir des « sites », qui regroupent des domaines, et des administrateurs de sites.
En plus de ses droits normaux, l'administrateur d'un site peut gérer entièrement ce site : création, suppression, modification d'un domaine ou d'une ressource, ajout et suppression de gestionnaires des réservations et d'administrateurs de domaines, gestion des mails automatiques.

### c) Les administrateurs restreints de domaines

Un administrateur de domaine est à la base un « usager » (voir plus bas) à qui l'administrateur a donné des droits supplémentaires pour administrer un ou plusieurs domaines.

Pour les domaines qu'ils administrent, les administrateurs restreints peuvent :

* créer, modifier ou supprimer des ressources ;
* dans le cas d'un domaine à accès restreint, ajouter ou supprimer des utilisateurs autorisés à y accéder ;
* gérer la liste des utilisateurs avertis automatiquement par mail lors des réservations d'une ressource ;
* gérer la liste des gestionnaires de chaque ressource du domaine (voir plus bas) ;
* activer ou désactiver un ou plusieurs types de réservation pour le domaine ;
* gérer les champs additionnels du domaine.

### d) Les gestionnaires de ressources

Un gestionnaire est à la base un « usager » (voir plus bas) à qui l'administrateur a donné des droits supplémentaires pour gérer une ou plusieurs ressources.

Pour les ressources dont ils ont la charge, les gestionnaires peuvent :

* supprimer ou modifier n'importe quelle réservation (selon le réglage dans _Réservations > Réglages_) ;
* modérer les réservations et valider les demandes de réservation ;
* être prévenus par mail de la réservation d'une ressource ou de la modification/suppression d'une réservation ;
* signaler qu'une réservation est en cours d'utilisation (sur les plannings, un symbole spécifique apparaît alors dans la case de la réservation) ;
* rendre temporairement indisponible une ressource (pour maintenance par exemple).

### e) Les usagers

Un usager :
* peut voir les réservations dans les domaines publics, réserver et modifier ou effacer ses propres réservations ;
* peut être prévenu par mail de la réservation d'une ressource ou de la modification/suppression d'une réservation ;
* a accès à la consultation de la disponibilité des ressources des domaines publics ;
* a accès au détail des réservations ;
* a accès à l'outil « Recherche - Rapports - Statistiques » (selon le paramétrage) ;
* a accès à la gestion de son compte pour modifier ses paramètres personnels (mot de passe, email, téléphones, affichage par défaut…), selon les autorisations données par l'administrateur.

Pour les domaines à accès restreint, seuls les usagers désignés par l'administrateur y ont accès. Ils y ont alors les mêmes possibilités que dans les domaines publics.
Par défaut, un usager (ni même un gestionnaire ou un administrateur restreint de domaine) ne peut pas effectuer une réservation dans le passé, ni modifier ou supprimer une réservation passée. Seul l'administrateur a cette possibilité. Il est néanmoins possible de l'autoriser ressource par ressource.

### f) Les gestionnaires des utilisateurs

Le gestionnaire des utilisateurs, en plus des possibilités d'un usager, peut :
* ajouter des utilisateurs ayant le statut « usager » ou « visiteur » ;
* modifier un utilisateur ayant le statut « usager » ou « visiteur » (nom, prénom, mot de passe, email, statut, état) ;
* supprimer un utilisateur ayant le statut « usager » ou « visiteur » ;
* traiter les demandes de création de compte ;
* gérer les groupes ;
* consulter les logs de connexion.

### g) Les visiteurs

Un « visiteur » peut voir les réservations dans les domaines publics (et dans les domaines à accès restreint selon la configuration) ainsi que le détail des réservations, mais il ne peut ni réserver, ni effacer, ni modifier une réservation. Selon le paramétrage, le visiteur a ou non accès à son compte et à l'outil « Recherche - Rapports - Statistiques ».
