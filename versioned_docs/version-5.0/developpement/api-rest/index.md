---
title: "API REST"
sidebar_position: 4
---

:::note
**Nouveauté GRR 5.0**
:::

L'API REST permet à une application (application mobile, outil interne...) de consulter les plannings et de gérer les réservations **au nom d'un utilisateur**, avec ses droits habituels. Elle s'active dans _(Administration => Système => Application interne)_ : voir la page [API REST](../../administration/systeme/application-interne/index.md) de la configuration, qui donne aussi la liste complète des points d'accès.

Cette page complète la configuration avec ce qu'il faut savoir pour écrire un client.

## 1 - Principes

* **Adresse :** `https://www.monsite.fr/grr/api/v1/` (affichée dans la page de configuration).
* **HTTPS obligatoire en pratique :** l'identifiant, le mot de passe puis le jeton circulent dans les requêtes.
* **Format :** les requêtes et les réponses sont en JSON (`Content-Type: application/json`).
* **Dates :** format ISO 8601 avec fuseau horaire, par exemple `2027-01-15T14:00:00+01:00`.
* **Droits :** ceux de l'utilisateur connecté. Une application ne peut jamais faire plus que ce que l'utilisateur peut faire dans GRR.

## 2 - Authentification

### Obtenir un jeton

```
curl -X POST https://www.monsite.fr/grr/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"login": "jdupont", "password": "...", "device_name": "Téléphone de Jean"}'
```

Réponse (code 201) :

```
{
  "data": {
    "token": "...",
    "token_type": "Bearer",
    "expires_at": "2027-02-14T10:00:00+01:00",
    "user": { ... }
  }
}
```

`device_name` est facultatif : il permet à l'utilisateur et à l'administrateur de reconnaître l'appareil. La durée de validité du jeton est réglée par l'administrateur (de 1 à 365 jours).

### Utiliser le jeton

Envoyez le jeton dans l'en-tête `Authorization` de chaque requête :

```
curl https://www.monsite.fr/grr/api/v1/me \
  -H "Authorization: Bearer <jeton>"
```

### Révoquer un jeton

* `DELETE /auth/token` : révoque le jeton utilisé (déconnexion de l'appareil),
* `DELETE /auth/tokens` : révoque tous les jetons de l'utilisateur.

Les règles de connexion de GRR s'appliquent aussi à l'API : connexions désactivées, horaires de connexion, compte inactif, changement de mot de passe obligatoire. Après plusieurs échecs, les tentatives depuis une même adresse IP sont bloquées quelques minutes (code 429).

## 3 - Réponses

Les données sont dans `data`, les informations complémentaires dans `meta` :

```
GET /entries?from=2027-01-15T00:00:00+01:00&to=2027-01-22T00:00:00+01:00&room_id=4

{
  "data": [ ... ],
  "meta": { "from": "...", "to": "...", "count": 12, "truncated": false }
}
```

* Sans `from` ni `to`, la période commence aujourd'hui et dure 7 jours. Elle est limitée à 366 jours.
* Une liste de réservations renvoie au plus 2 000 éléments : si `meta.truncated` vaut `true`, réduisez la période.
* À la création d'une réservation, `meta.warnings` peut contenir des avertissements qui n'empêchent pas l'enregistrement.

## 4 - Erreurs

Toutes les erreurs ont la même forme, y compris les adresses inconnues (404) :

```
{ "error": { "code": "invalid_period", "message": "« to » doit être postérieur à « from ».", "details": { ... } } }
```

`code` est stable et peut être testé par l'application ; `message` est un texte lisible à afficher à l'utilisateur ; `details` est facultatif.

| Statut HTTP | Code par défaut | Cas |
| :---------: | :-------------- | :-- |
| 400 | `bad_request` | Requête mal formée (`invalid_json` : corps qui n'est pas un objet JSON valide) |
| 401 | `unauthenticated` | Jeton absent, invalide ou expiré |
| 403 | `forbidden` | Droits insuffisants |
| 404 | `not_found` | Élément ou adresse introuvable |
| 405 | `method_not_allowed` | Méthode HTTP non prise en charge par la route |
| 409 | `conflict` | Créneau déjà réservé (`slot_unavailable`, les réservations en conflit sont dans `details.conflicts`) |
| 422 | `unprocessable` | Données refusées (période invalide, durée maximale dépassée, champ obligatoire manquant...) |
| 429 | `too_many_attempts` | Trop de tentatives de connexion échouées |
| 503 | `api_disabled`, `maintenance`, `busy` | API désactivée, GRR en maintenance ou serveur occupé |

Pour les erreurs 4xx, le champ `code` est souvent plus précis que le code par défaut (par exemple `invalid_period`, `max_duration_exceeded`, `too_far_in_advance`).

## 5 - Créer une réservation

```
curl -X POST https://www.monsite.fr/grr/api/v1/entries \
  -H "Authorization: Bearer <jeton>" \
  -H "Content-Type: application/json" \
  -d '{
    "room_id": 4,
    "start": "2027-01-15T14:00:00+01:00",
    "end": "2027-01-15T15:30:00+01:00",
    "name": "Point projet",
    "type": "A",
    "notify": true
  }'
```

Les contrôles sont les mêmes que dans le formulaire de réservation : droits sur la ressource, conflits, horaires et durée maximale du domaine, champs obligatoires. Le détail des champs est sur la page [API REST](../../administration/systeme/application-interne/index.md) de la configuration.

## 6 - Conseils

* Stockez le jeton dans le stockage sécurisé de l'appareil, jamais le mot de passe.
* Gérez l'erreur 401 en redemandant l'identifiant et le mot de passe à l'utilisateur.
* Utilisez `GET /status` pour vérifier que l'API est active avant d'afficher l'écran de connexion.
* Si GRR est installé dans un sous-dossier (ex. `/grr/`), l'API répond sur `/grr/api/v1/...`.
