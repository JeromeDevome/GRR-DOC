---
title: "Nettoyage BDD"
sidebar_position: 4
---

Cette page permet de nombreuses actions sur la base de données. Attention : **ces actions sont irréversibles et peuvent avoir des conséquences graves.**

## Gestion de la base de données

### Informations sur la BDD

Nombre d'enregistrements de chaque table de GRR.

### Sauvegarde de la base GRR

:::tip
Faites des sauvegardes régulières, surtout avant une mise à jour ou une modification importante de la configuration. Sauvegardez aussi votre serveur complet, et en particulier le dossier `personnalisation` (qui contient les clés secrètes de `connect.inc.php`).
:::

**Lancer une sauvegarde** crée un fichier de sauvegarde complet de la base, qui permet si nécessaire de la restaurer.

Les tables des modules sont incluses, à condition que le module respecte le [nommage des tables](../../../developpement/modules/index.md#nommage-des-tables) (`_y_` pour les modules DEVOME, `_x_` pour les autres). Les fichiers des modules, dans `personnalisation/modules`, sont à sauvegarder séparément.

Le contenu de certaines tables non essentielles n'est pas sauvegardé, pour ne pas alourdir le fichier (logs de connexion, d'envoi de mails…).

:::warning
Si un message du type « Maximum execution time exceeded » apparaît quelques instants après le lancement de la sauvegarde, la sauvegarde a échoué. Vérifiez que votre fichier de sauvegarde est complet.
:::

La sauvegarde peut aussi être automatisée : voir [Application interne](../application-interne/index.md). Le [tableau de bord](../../tableau-de-bord/index.md) signale une dernière sauvegarde de plus d'un mois.

### Restauration de la base GRR

En cas de perte de données ou de problème sur la base, cette fonction la remet dans l'état d'une sauvegarde. Sélectionnez un fichier créé avec « Lancer une sauvegarde ».

:::warning
La restauration efface toutes les données actuelles de la base. Tous les utilisateurs connectés, vous compris, sont déconnectés. Faites d'abord une sauvegarde et assurez-vous d'être le seul connecté.
:::

## Actions

**Valider toutes les réservations en attente de modération (sans notification)** : toutes les réservations en attente de modération sont acceptées. Aucun mail n'est envoyé.

**Purge des comptes et des réservations associées** : ouvre une page qui permet :
* de **purger les comptes externes n'ayant pas de privilèges** ;
* de **purger les comptes externes et leurs réservations** ;
* de **nettoyer les tables de liaison** des comptes utilisateurs (opération de maintenance, normalement inutile et sans conséquence sur le fonctionnement de GRR).

Faites une sauvegarde de la base au préalable.

## Supprimer avant une date

Supprime des éléments antérieurs à une date :
* logs de connexion ;
* suivi des mails ;
* logs réservations ;
* réservations.

Pour supprimer des réservations domaine par domaine, utilisez plutôt [Suppression par dates](../../reservations/suppression-par-dates/index.md).

## Supprimer l'ensemble

Supprime tous les éléments, sans notion de date :
* logs de connexion ;
* suivi des mails ;
* logs réservations ;
* calendrier vacances ;
* calendrier jours fériés ;
* calendrier hors réservation ;
* réservations supprimées ;
* réservations & logs de réservations ;
* utilisateurs ayant le statut visiteur ;
* utilisateurs ayant le statut usager ;
* groupes.
