---
title: "Application interne"
sidebar_position: 2
---

## API REST

:::note
Nouveauté GRR 5.
:::

L'API REST permet à des applications (application mobile, outils internes…) de consulter les plannings et de gérer les réservations **au nom d'un utilisateur, avec ses droits**. Chaque application obtient un jeton avec l'identifiant et le mot de passe GRR de l'utilisateur.

### Réglages

* **Activer l'API REST** ; l'adresse de l'API est affichée (de la forme `https://www.monsite.fr/grr/api/v1`).
* **Durée de validité des jetons** (en jours, de 1 à 365 ; 30 par défaut).
* Le nombre de **jetons actifs** est affiché.
* **Révoquer tous les jetons à l'enregistrement** : toutes les applications devront se reconnecter.

:::warning
Utilisez l'API uniquement en **HTTPS** : les identifiants et les jetons transitent dans chaque requête.
:::

### Utilisation

Les échanges se font en JSON. Les dates sont au format ISO 8601 (par exemple `2026-12-20T14:00:00+01:00` ou `2026-12-20`).

**1. Obtenir un jeton** :

```http
POST /api/v1/auth/token
Content-Type: application/json

{"login": "jdupont", "password": "••••••••", "device_name": "Mon application"}
```

La réponse contient le jeton (`token`), son type (`Bearer`), sa date d'expiration et l'utilisateur. Après plusieurs échecs, les demandes sont temporairement refusées.

**2. Appeler l'API** avec l'en-tête :

```http
Authorization: Bearer <jeton>
```

### Points d'accès

| Méthode | Adresse | Rôle |
| :--- | :--- | :--- |
| GET | `/status` | État de l'API (version, heure et fuseau du serveur, multisite) |
| POST | `/auth/token` | Obtenir un jeton |
| DELETE | `/auth/token` | Révoquer le jeton utilisé |
| DELETE | `/auth/tokens` | Révoquer tous les jetons de l'utilisateur |
| GET | `/me` | Utilisateur connecté |
| GET | `/me/entries` | Réservations de l'utilisateur (`from`, `to`) |
| GET | `/sites` | Sites |
| GET | `/areas` | Domaines (`site_id` facultatif) |
| GET | `/areas/{id}` | Un domaine |
| GET | `/areas/{id}/rooms` | Ressources d'un domaine |
| GET | `/areas/{id}/types` | Types de réservation d'un domaine |
| GET | `/areas/{id}/extra-fields` | Champs additionnels d'un domaine |
| GET | `/rooms/{id}` | Une ressource |
| GET | `/entries` | Réservations (`from`, `to`, `area_id`, `room_id`) |
| GET | `/entries/{id}` | Une réservation |
| POST | `/entries` | Créer une réservation |
| DELETE | `/entries/{id}` | Supprimer une réservation (`series` : 0 = cette réservation, 1 = toute la série, 2 = celle-ci et les suivantes) |

Pour les listes de réservations, la période par défaut commence aujourd'hui et dure 7 jours ; elle est limitée à 366 jours.

**Créer une réservation** :

```json
{
  "room_id": 12,
  "start": "2026-12-21T09:00:00+01:00",
  "end": "2026-12-21T10:00:00+01:00",
  "name": "Réunion d'équipe",
  "description": "Texte facultatif",
  "type": "A",
  "beneficiary": "jdupont",
  "extra_fields": {"3": "valeur"},
  "notify": true
}
```

`room_id`, `start`, `end` et `name` (80 caractères maximum) sont obligatoires. `type` est la lettre du type de réservation, `beneficiary` l'identifiant GRR du bénéficiaire (si l'utilisateur a le droit de réserver pour d'autres), `extra_fields` les valeurs des champs additionnels par identifiant, et `notify` l'envoi des mails automatiques (vrai par défaut).

Les mêmes règles que dans l'interface s'appliquent : droits, conflits, délais, quotas, modération…

## Méthode d'exécution automatique de tâches

Certaines fonctionnalités de GRR nécessitent l'exécution automatique de tâches : par exemple la suppression des réservations « sous réserve » non confirmées, ou l'envoi d'une notification de retard en cas de non restitution d'une ressource.

Deux configurations sont possibles :

1. **La tâche automatique est déclenchée une fois par jour lors de la connexion du premier utilisateur.**
   * Avantage : aucune configuration, natif à GRR.
   * Inconvénient : sans visite, le script n'est pas lancé.
2. **La tâche automatique est déclenchée par l'exécution du script `verif_auto_grr.php`**, à programmer sur le serveur (tâche cron par exemple). Renseignez alors le **mot de passe** utilisé pour l'exécution du script et, si vous l'utilisez en tâche cron, le **chemin complet** du dossier d'installation de GRR.
   * Avantage : lancé automatiquement à l'heure configurée.
   * Inconvénients : configuration d'une tâche sur le serveur, maintenance supplémentaire en cas de changement.

:::warning
L'option 2 n'est pas disponible dans l'offre MyGRR.
:::

## Exécution automatique de la sauvegarde

:::note
MyGRR Cloud : les serveurs sont sauvegardés automatiquement tous les jours.
:::

Une sauvegarde automatique de la base peut être déclenchée par l'exécution du script `admin/admin_save_mysql.php`, par exemple avec une tâche « cron ».
Pour activer cette fonctionnalité, définissez un mot de passe. Par exemple, si le mot de passe est `jamesbond007`, l'adresse http://mon-site.fr/grr/admin/admin_save_mysql.php?p_mdp=jamesbond007 déclenche la sauvegarde.

Choisissez un mot de passe complexe, avec lettres, chiffres et caractères spéciaux. Une case permet de **supprimer le mot de passe enregistré**, ce qui désactive la sauvegarde automatique.

Les sauvegardes manuelles et la restauration se font dans [Nettoyage BDD](../nettoyage-bdd/index.md).

Pour écrire une application qui utilise l'API (format des réponses, codes d'erreur, exemples), voir [Développement > API REST](../../../developpement/api-rest/index.md).
