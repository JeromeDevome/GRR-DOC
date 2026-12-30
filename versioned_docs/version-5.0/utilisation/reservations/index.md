---
title: "Réserver une ressource"
sidebar_position: 2
---

Pour réserver, cliquez sur un créneau libre du planning (le « + ») ou sur le bouton « Réserver ».

### Le formulaire de réservation

Le formulaire contient selon la configuration :

* **Réservation au nom de** : si vous avez le droit de réserver pour un autre utilisateur ou une personne extérieure (voir [Propriétaires et bénéficiaires](../../les-utilisateurs/proprietaires-et-beneficiaires/index.md)) ;
* **Brève description** et **Description complète** : facultatives, obligatoires ou masquées selon le réglage du [domaine](../../administration/structure/domaines/index.md) ;
* **Début** et **Fin** (ou **Durée**) de la réservation, ou les créneaux prédéfinis du domaine ; option « Toute la journée » ;
* **Domaine** et **Ressources** : plusieurs ressources peuvent être réservées en une fois ;
* **Type** de réservation ;
* les **champs additionnels** du domaine ;
* les options de la ressource : nombre de participants maximum, statut de la clé, courrier de validation, réservation à confirmer…
* la **périodicité**.

Le formulaire contrôle la saisie **en direct** : les champs en erreur et les conflits avec d'autres réservations sont signalés avant l'enregistrement.

Les champs obligatoires sont marqués d'un astérisque (*).

### La périodicité

Si l'administrateur l'autorise, une réservation peut être répétée :
* chaque jour ;
* chaque semaine, ou une semaine sur 2, 3, 4 ou 5 (en choisissant les jours) ;
* chaque mois à la même date, ou le même jour de la semaine (par exemple le 2ème mardi du mois) ;
* chaque année à la même date ;
* selon les jours cycle, si ce module est actif.

Les options **Hors jours fériés** et **Hors vacances scolaires** (si elles sont activées) évitent de créer des réservations ces jours-là. Les journées du calendrier hors réservation sont toujours ignorées.

Le domaine peut limiter la durée maximale d'une périodicité (nombre de jours entre la première et la dernière occurrence).

Depuis la fiche d'une réservation périodique, vous pouvez modifier ou effacer toute la série, ou effacer les réservations postérieures à une date.

### Réservations modérées et à confirmer

* Sur une ressource **modérée**, la réservation n'est effective qu'après validation par un gestionnaire de la ressource ou un administrateur du domaine. Le bénéficiaire est prévenu de la décision par mail. Les réservations en attente sont regroupées dans une liste que les gestionnaires peuvent trier et filtrer par colonne, pour en accepter ou en refuser plusieurs à la fois.
* Sur une ressource qui accepte les réservations **sous réserve**, la réservation doit être confirmée avant la date indiquée ; à défaut, elle est supprimée automatiquement.

### Participants

Si la ressource le permet, le créateur de la réservation indique un nombre maximal de participants. Les utilisateurs autorisés s'inscrivent ensuite depuis la fiche de la réservation (« Je m'inscris ») ; le gestionnaire peut aussi inscrire des participants.

### Fichiers joints

Si le domaine l'autorise, des fichiers peuvent être joints à une réservation. Les droits de consultation et de téléversement sont définis par [domaine](../../administration/structure/domaines/index.md).

* **Formats acceptés** : images JPG, PNG, GIF et WebP, et documents PDF.
* **Taille maximale** : 5 Mo par fichier par défaut. L'administrateur du serveur peut la changer, en octets, avec `$gc_TailleMaxDocResa` dans `personnalisation/configperso.inc.php`, dans la limite acceptée par PHP.
* **Consulter** : le fichier se télécharge depuis la fiche de la réservation. Il faut être connecté, avoir accès à la fiche et avoir le droit de consultation. Un lien transmis à une personne qui n'a pas ces droits ne fonctionne pas.
* **Ajouter ou supprimer** depuis la fiche : il faut pouvoir modifier la réservation et avoir le droit de téléverser des fichiers.
