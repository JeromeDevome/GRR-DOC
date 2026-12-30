---
title: "Réglages"
sidebar_position: 1
---

Page _Réservations > Réglages_. Elle reprend une grande partie des anciens onglets « Accès et droits », « Apparence », « Interactivité » et « Fonctionnalités » de la configuration générale.

## Accès et droits

**Début et fin des réservations** : aucune réservation n'est possible en dehors de ces dates.

:::warning
Agrandir la plage n'a pas d'incidence, mais la réduire **supprime toutes les réservations** en dehors de la nouvelle plage, de façon **irréversible**.
:::

:::tip
Lorsque la période de réservation est fermée, les administrateurs voient dans le planning un lien « Ouvrir les dates de réservation » qui mène à ce réglage. Le [tableau de bord](../../tableau-de-bord/index.md) signale aussi une période fermée ou bientôt fermée.
:::

Pour les trois réglages suivants, les choix possibles vont de « N'importe qui allant sur le site, même s'il n'est pas connecté » à « Il faut obligatoirement être connecté et être administrateur général », en passant par visiteur, usager, gestionnaire d'une ressource, administrateur du domaine et administrateur de site.

* **Qui a accès à la fiche de description d'une ressource ?** (fiche de présentation : description, capacité, images)
* **Qui a accès à la fiche de réservation détaillée d'une ressource ?** (popup ou page de la réservation, selon le réglage d'affichage ci-dessous)
* **Qui peut accéder à la page d'édition d'une ressource ?** (au minimum gestionnaire d'une ressource)

### Suppression/Modification de réservations

Pour les utilisateurs :
* Un utilisateur ne peut pas supprimer ou modifier une réservation en cours, ni créer une réservation sur un créneau « entamé ».
* Un utilisateur peut supprimer ou modifier dans certaines conditions une réservation en cours (dont il est bénéficiaire) et créer une réservation sur un créneau « entamé ».
* Un utilisateur peut modifier dans certaines conditions une réservation en cours (dont il est bénéficiaire), mais ne peut pas créer ni supprimer une réservation sur un créneau « entamé ».

Pour les gestionnaires d'une ressource :
* Un gestionnaire ne peut pas supprimer ou modifier les réservations de la ressource, sauf celles dont il est l'auteur.
* Un gestionnaire peut supprimer ou modifier n'importe quelle réservation de la ressource.

### Quotas

**Nombre max. de réservations par utilisateur** (-1 si pas de restriction). Cette restriction s'applique à toutes les ressources confondues. Elle ne s'applique pas si l'utilisateur est gestionnaire de la ressource concernée. Il est aussi possible de fixer un maximum par domaine et par ressource : c'est la restriction la plus forte qui s'applique.

## Fonctionnalités

* **Sélection de date directe** : affiche un sélecteur de date pour aller directement au jour voulu.
* **Autoriser la périodicité dans les réservations** : répétition journalière, hebdomadaire, mensuelle…
  * **Option « Hors jours fériés »** _(nouveauté GRR 5)_ : propose de ne pas créer de réservation les [jours fériés](../../calendriers/jours-feries/index.md) ;
  * **Option « Hors vacances scolaires »** _(nouveauté GRR 5)_ : propose de ne pas créer de réservation pendant les [vacances](../../calendriers/vacances/index.md).
* **Afficher la gestion des salles par courrier** : permet de générer un PDF en forme de courrier, avec les coordonnées du destinataire et les informations de la réservation. Le logo et le nom de l'établissement y figurent. Ce PDF n'est pas modifiable dans l'administration.
* **Échanger deux réservations** : permet, sous certaines conditions, l'échange de deux réservations.
* **Glisser-déposer les réservations** _(nouveauté GRR 5)_ : déplacement, étirement et, avec l'option précédente, échange des réservations dans les plannings. Voir [Glisser-déposer](../../../utilisation/glisser-deposer/index.md).
* **Jours cycle** : active le module [Jours cycle](../../calendriers/jours-cycle/index.md).

## Formulaire de contact pour réservation

Ce formulaire permet à des personnes de demander une réservation. Depuis GRR 5, les demandes sont enregistrées et validées par un gestionnaire : voir [Demandes de réservation](../../../utilisation/demandes-de-reservation/index.md).

* **Disponibilité du formulaire** : désactivé ; activé pour les personnes non connectées et pour le statut visiteur ; activé pour le statut visiteur (connectés) uniquement. Pour les personnes non connectées, l'accès à GRR ne doit pas exiger de connexion.
* **Adresse mail du destinataire** : plusieurs adresses possibles, séparées par des points-virgules (sans espace).
* **Envoyer une copie à l'utilisateur**.
* **Utiliser le captcha** : limite les envois par des robots ; inutile sur un serveur qui n'est pas ouvert sur internet.
* **Type des réservations créées à partir des demandes** : type donné à la réservation lorsqu'un gestionnaire valide une demande. S'il n'est pas autorisé dans le domaine de la ressource, le type par défaut du domaine est utilisé.
* **Texte affiché avant le formulaire**.

## Performance

L'activation permet de retirer le « + » du planning lorsqu'aucun créneau n'est disponible, mais elle peut ralentir l'affichage selon votre configuration (nombre de ressources, taille des créneaux…) :
* Calcul des plages libres en vue semaine (toutes les ressources) ;
* Calcul des plages libres en vue mois ;
* Calcul des plages libres en vue mois (toutes les ressources).

## Apparence

### Choix des paramètres d'affichage par défaut

Ces paramètres s'appliquent aux utilisateurs qui n'ont pas eux-mêmes choisi leurs paramètres d'affichage.

* **Type d'affichage des listes des domaines et des ressources** : arborescence, liste déroulante ou boutons. Certains sont préférables selon le nombre de domaines et de ressources.
* **Site, domaine et ressource(s) par défaut** : vérifiez que les utilisateurs ont bien accès au domaine choisi.
* **Appliquer à tous les utilisateurs** : applique ces paramètres aux utilisateurs déjà créés.
* **Affichage du menu** (calendrier, domaines et ressources) : à gauche, en haut, ou pas de menu (déconseillé si vous avez plusieurs ressources).

### Affichage des plannings

* Affichage de la légende ;
* Affichage de la légende des icônes _(nouveauté GRR 5)_ ;
* Affichage de l'imprimante ;
* Affichage du bouton « Générer pdf » ;
* Afficher les jours fériés ;
* Afficher les vacances ;
* Nombre de calendriers à afficher sur chaque planning ;
* **Nombre max de réservations à afficher** : au-delà, certaines vues du planning affichent « … ».

### Affichage des informations sur les réservations dans les vues journée, semaine et mois

Pour chaque statut, choisissez ce qui est affiché dans la case des réservations, dans l'info-bulle (au survol), ou masqué.

|                        | Non connecté | Visiteur | Usager | Gestionnaire de ressource | Administrateur |
|:-----------------------|:------------:|:--------:|:------:|:-------------------------:|:--------------:|
| Bénéficiaire           | N/A/I | N/A/I | N/A/I | N/A/I | N/A/I |
| Créateur _(nouveauté GRR 5)_ | N/A/I | N/A/I | N/A/I | N/A/I | N/A/I |
| Horaires               | N/A/I | N/A/I | A/I   | A/I   | A/I   |
| Brève description      | N/A/I | N/A/I | N/A/I | N/A/I | N/A/I |
| Description complète   | N/A/I | N/A/I | N/A/I | N/A/I | N/A/I |
| Type                   | N/A/I | N/A/I | N/A/I | N/A/I | N/A/I |

Légende : N = ne pas afficher, A = afficher, I = info-bulle. Les horaires restent toujours visibles pour les utilisateurs connectés.

Options complémentaires :
* **Ouvrir les pages au format imprimable dans une nouvelle fenêtre** du navigateur ;
* **Affichage des informations des réservations sous forme de popup** (sinon, en page) ;
* **Affichage des « pop-up » de confirmation** après la création/modification/suppression d'une réservation.

### Affichage des liens email dans les fiches détaillées de réservation

Dans les fiches détaillées, des « liens email » permettent de contacter les auteurs de la réservation. Indiquez à partir de quel niveau d'utilisateur ces liens sont affichés.

## Formulaire de réservation

* **Hauteur maximale de la liste déroulante des ressources**.
* **Disposition du formulaire** : standard (2 colonnes côte à côte) ou formulaire centré et empilé verticalement. La disposition centrée est plus adaptée aux mobiles.

Les rubriques « brève description » et « description complète » se règlent désormais par [domaine](../../structure/domaines/index.md).
