---
title: "Ressources"
sidebar_position: 3
---

Une ressource est un élément réservable (une salle, une voiture, un vidéoprojecteur, une personne…). Chaque ressource appartient à un unique domaine.

Chaque ressource a sa propre configuration, qui s'ajoute aux paramètres du domaine auquel elle est rattachée.

:::note
Selon le réglage _Qui peut accéder à la page d'édition d'une ressource ?_ (voir [Réservations > Réglages](../../reservations/reglages/index.md)), les gestionnaires de la ressource peuvent aussi la modifier.
:::

#### Renseignements divers
* Un **nom**, affiché dans le planning et les statistiques.
* Une **description**, affichée sous le nom de la ressource dans les plannings.
* Le **domaine** auquel elle est rattachée.
* Un **ordre d'affichage** dans le menu et dans les vues regroupant toutes les ressources d'un domaine.
* **Qui peut voir cette ressource** (et éventuellement réserver selon les droits attribués) ? Si le domaine est restreint, ce réglage ne remplace pas l'accès au domaine.
  * N'importe qui allant sur le site, même s'il n'est pas connecté
  * Il faut obligatoirement être connecté, même en simple visiteur
  * Il faut obligatoirement être connecté et avoir le statut « utilisateur »
  * Il faut obligatoirement être connecté et être au moins gestionnaire d'une ressource
  * Il faut obligatoirement se connecter et être au moins administrateur du domaine
  * Il faut obligatoirement être connecté et être administrateur de site
  * Il faut obligatoirement être connecté et être administrateur général
* **Déclarer cette ressource temporairement non disponible** : c'est signalé sur les plannings et toute nouvelle réservation ou modification devient impossible (sauf pour l'administrateur et les gestionnaires de la ressource).
* **Ressource restreinte** : si la case est cochée, seuls les utilisateurs autorisés peuvent réserver cette ressource (voir [Ressources restreintes](../../droits-d-acces/ressources-restreintes/index.md)).
* **Réservations confidentielles** _(nouveauté GRR 5)_ : dans les plannings, le détail des réservations de la ressource n'est visible que par leur bénéficiaire et par les gestionnaires et administrateurs.
* **Rendre visible la fiche de présentation de la ressource** dans l'interface publique : une icône apparaît dans le planning et ouvre la fiche (nom, description, capacité, images).
* **Afficher la description complète dans le titre des plannings** : elle s'affiche alors sous le nom et la description.
* **Description complète** (visible dans la fiche de présentation) : texte avec mise en forme (liste, gras, surlignage, tableau, lien).

#### Images de la ressource

:::note
Nouveauté GRR 5 : plusieurs images par ressource.
:::

Ajoutez une ou plusieurs images pour la fiche de présentation (formats png, jpg, gif et webp). Choisissez la **photo principale** ; chaque image peut être supprimée individuellement.

#### Réservations

**Pour une nouvelle réservation ou la modification d'une réservation, l'utilisateur spécifie la date/heure de début et** :
- la durée de la réservation,
- ou la date/heure de fin de la réservation.

**Nombre de personnes maximum autorisé dans la salle** (0 s'il ne s'agit pas d'une salle) : information à titre indicatif.

**Nombre maximum de réservations de cette ressource par utilisateur** : -1 par défaut, pas de restriction. La valeur 0 empêche tout utilisateur de réserver. Une valeur supérieure limite le nombre de réservations à venir.

_Exemple : le paramètre est à 2. Nous sommes le 1er février, l'utilisateur a une réservation le 7 et le 14 février : il ne peut pas poser de troisième réservation sur cette ressource. Le 8 février, il pourra en poser une nouvelle._

**Nombre maximal de jours au-delà duquel l'utilisateur ne peut pas réserver ou modifier une réservation** (-1 si pas de restriction).
_Exemple : une valeur égale à 30 signifie qu'un utilisateur ne peut réserver une ressource que 30 jours à l'avance au maximum._

**Temps en minutes en-deçà duquel l'utilisateur ne peut pas réserver ou modifier une réservation** (0 si pas de restriction).
_Exemple : une valeur égale à 60 signifie qu'un utilisateur ne peut pas réserver ou modifier une réservation moins de 60 minutes avant son début._

Ces limitations ne concernent pas les gestionnaires de la ressource ni les administrateurs du domaine.

**Poser des réservations « sous réserve »** : indiquez une valeur différente de 0 pour activer cette fonctionnalité. La valeur désigne le nombre maximal de jours dont dispose le réservant pour confirmer sa réservation. Les réservations non confirmées sont supprimées automatiquement (voir les [tâches automatiques](../../systeme/application-interne/index.md)).

**Qui peut réserver au nom d'autres utilisateurs** (hormis les administrateurs) :
- personne,
- uniquement les administrateurs restreints,
- les gestionnaires de la ressource,
- tous les utilisateurs.

Une liste de tous les utilisateurs de GRR et un champ pour les personnes extérieures sont alors affichés dans le formulaire de réservation (voir [Propriétaires et bénéficiaires](../../../les-utilisateurs/proprietaires-et-beneficiaires/index.md)).

**Permettre les réservations dans le passé** ainsi que les modifications/suppressions de réservations passées. Si la case n'est pas cochée, un usager (ni même un gestionnaire ou un administrateur restreint) ne peut pas réserver dans le passé, ni modifier ou supprimer une réservation passée. Seul l'administrateur général a cette possibilité.

**Ne pas permettre aux utilisateurs** (hormis les gestionnaires et les administrateurs) **de modifier ou de supprimer leurs propres réservations.**

#### Configuration des fonctionnalités

**Modérer les réservations de cette ressource** : une réservation n'est effective qu'après validation par un administrateur du domaine ou un gestionnaire de la ressource. Le bénéficiaire est prévenu de la décision par mail (si l'envoi des mails est activé).

**Activer la fonctionnalité « ressource empruntée/restituée »** : la fiche de réservation propose alors :
- La ressource a été restituée (à choisir aussi si vous n'utilisez pas cette fonctionnalité) ;
- Signaler que la ressource est empruntée dans le cadre de cette réservation ;
- Signaler que la ressource est empruntée dans le cadre de cette réservation et envoyer quotidiennement un mail notifiant le retard ;
- et : Envoyer immédiatement un mail de notification de retard (non restitution dans les délais).

**Activer la fonctionnalité « gestion des clés »** : la fiche de réservation propose une case « clé empruntée ».

**Participants** :
* **Qui peut utiliser la fonctionnalité « participant »** lors de la création d'une réservation ;
* **Qui peut s'inscrire en tant que participant** ;
* **Nombre de participants par défaut**.

La personne qui pose une réservation indique un nombre maximum de participants ; les utilisateurs autorisés peuvent ensuite s'inscrire.
_Exemple : un utilisateur réserve une salle pour un cours et indique 10 participants ; les 10 premiers utilisateurs qui cliquent sur « Je m'inscris » dans la réservation sont inscrits._
La fonctionnalité peut servir pour des formations, du covoiturage, des concours…

#### Couleur dans les plannings

:::note
Nouveauté GRR 5.
:::

**Utiliser une couleur propre à la ressource** : si l'option est activée, la couleur de fond, la couleur du texte et la couleur des icônes choisies remplacent celles du type de réservation dans les plannings. Un aperçu est affiché.
