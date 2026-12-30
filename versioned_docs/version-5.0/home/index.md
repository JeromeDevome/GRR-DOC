---
title: "Accueil"
sidebar_position: 1
---

# Documentation de GRR 5

:::info
La version 5 est en cours de développement. Cette documentation évolue avec elle.
:::

GRR (Gestion et Réservation de Ressources) est un système de gestion et de réservation de ressources.

GRR est particulièrement adapté à la gestion et à la réservation de salles et de matériels, mais il peut également servir de mini-agenda partagé.

Il s'agit d'une adaptation d'une application PHP/SQL sous licence GPL : MRBS (http://mrbs.sourceforge.net). Cette adaptation est également sous licence GPL, donc libre et gratuite.

## Nouveautés de la version 5

**Socle technique**
* Passage progressif au framework **Symfony** : les plannings, la réservation, le compte utilisateur et les rapports sont désormais servis par Symfony.
* PHP 8.3 minimum, compatible jusqu'à PHP 8.6. Le module Apache `mod_rewrite` est nécessaire.
* Toutes les requêtes SQL passent en mode préparé et tous les formulaires sont protégés contre les attaques CSRF.
* Les mots de passe de configuration (serveur SMTP, annuaire LDAP) sont chiffrés dans la base.
* [Installation avec Docker](../installation-et-mise-a-jour/installation-docker/index.md), en plus de l'installation classique.
* 12 langues : français (et ses variantes belge, canadienne, suisse et luxembourgeoise), anglais, allemand, espagnol, italien, portugais, grec, polonais, néerlandais, danois, finnois et suédois.

**Administration**
* Nouveau menu d'administration, regroupé par thèmes (Structure, Calendriers, Utilisateurs, Droits d'accès, Réservations, Notifications, Apparence, Authentification, Système).
* [Tableau de bord](../administration/tableau-de-bord/index.md) personnalisable par widgets.
* Champ de recherche des paramètres dans la barre de l'administration.
* Les anciens onglets de la « Configuration générale » sont répartis dans les pages de réglages de chaque thème.
* [Import](../administration/reservations/importer/index.md) unifié : réservations, utilisateurs, groupes et types de réservation, avec association des colonnes et contrôle avant import.
* Les [groupes](../administration/utilisateurs/groupes/index.md) peuvent recevoir des droits (sites, domaines, ressources) transmis à leurs membres.
* Choix du fuseau horaire dans l'administration.
* Recherche des mises à jour des [modules](../administration/systeme/modules/index.md).

**Réservations et plannings**
* [Glisser-déposer](../utilisation/glisser-deposer/index.md) des réservations : déplacement, étirement du début ou de la fin, échange de deux réservations.
* Formulaire de réservation repensé : erreurs de saisie et conflits affichés en direct.
* Périodicité : options « Hors jours fériés » et « Hors vacances scolaires », durée maximale d'une périodicité par domaine.
* [Demandes de réservation](../utilisation/demandes-de-reservation/index.md) enregistrées dans GRR et validées par un gestionnaire.
* Couleur propre à une ressource, plusieurs images par ressource, réservations confidentielles.
* Légende des icônes et affichage du créateur de la réservation sur les plannings.
* Tri et filtres dans la liste des réservations à modérer.

**Comptes et sécurité**
* [Réinitialisation du mot de passe](../utilisation/mon-compte/index.md) par l'utilisateur depuis la page de connexion.
* Règles de complexité des mots de passe, blocage après plusieurs échecs de connexion.
* [Code de mise à jour](../installation-et-mise-a-jour/mise-a-jour-depuis-version-greater-than-4/index.md#le-code-de-mise-à-jour) demandé avant de mettre à jour la base de données.
* [Fichiers joints](../utilisation/reservations/index.md#fichiers-joints) aux réservations accessibles uniquement aux personnes autorisées.
* Téléphones mobile et fixe dans la fiche utilisateur, mail de création de compte.
* [API REST](../administration/systeme/application-interne/index.md) pour les applications externes.
* Installation de GRR comme [application](../utilisation/application/index.md) (PWA) sur ordinateur ou mobile.

## Les principales fonctionnalités de GRR

* l'accès à l'outil de gestion partagée via n'importe quel navigateur web ;
* l'administration de plusieurs types de ressources partagées (salles, voitures, matériels…) ;
* la gestion des réservations de ces ressources (création, modification, suppression, glisser-déposer) ;
* la gestion du type d'accès à une ressource : accès restreint à certains utilisateurs ou non ;
* les réservations périodiques ;
* un calendrier des jours inaccessibles aux réservations ;
* des jours fériés et des jours de vacances, mis en évidence sur les plannings et recopiables dans le calendrier hors réservations ;
* des réservations « sous réserve », à confirmer avant une date fixée ;
* des réservations « avec modération » ;
* des réservations au nom d'autres utilisateurs ou de personnes extérieures ;
* des champs additionnels définis domaine par domaine ;
* des « jours cycle » ;
* une gestion fine des mails automatiques ;
* la délégation à des utilisateurs de l'administration de certains sites ou domaines, et de la gestion des réservations de certaines ressources ;
* l'indication qu'une réservation est « en cours d'utilisation » (ressource empruntée) ;
* l'indisponibilité temporaire d'une ressource, pour maintenance par exemple ;
* une fiche de présentation avec images pour chaque ressource ;
* la visualisation du planning sous différentes formes (jour, semaine, mois, année) ;
* le choix du type d'accès à l'application (connexion obligatoire ou non pour consulter) ;
* le paramétrage par domaine de l'affichage du planning (heures de début et de fin de journée, plus petit bloc réservable… ou créneaux prédéfinis) ;
* pour chaque ressource, un nombre maximal de jours au-delà duquel l'utilisateur ne peut pas réserver, et un délai en-deçà duquel il ne peut plus réserver ou modifier ;
* la réservation ou la libération rapide de journées entières sur plusieurs ressources de plusieurs domaines ;
* la gestion des clés et des participants ;
* une API REST et une installation en application.
