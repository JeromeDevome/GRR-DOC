---
title: "Installation avec Docker"
sidebar_position: 1.5
---

:::note
Docker est facultatif : l'[installation classique](../installation/index.md) reste possible. Cette page s'adresse aux personnes qui connaissent déjà Docker.
:::

## Installation

Depuis la racine des fichiers de GRR :

1. Copiez le modèle de configuration avec `cp docker/env.example .env`, puis renseignez `DB_PASSWORD` dans `.env`.
2. Lancez `docker compose up -d --build`.
3. Ouvrez `http://localhost:8080/installation/install_mysql.php` et suivez l'assistant :
   * l'adresse du serveur (`db`) et l'utilisateur sont proposés ; saisissez le mot de passe `DB_PASSWORD` ;
   * choisissez la base existante `grr`, sans en créer une nouvelle ;
   * corrigez l'adresse (URL) de GRR proposée, qui ne contient pas le port et commence toujours par `https://`.

:::warning
Terminez l'assistant avant de rendre le site accessible de l'extérieur.
:::

`DB_PASSWORD`, `DB_USER` et `DB_NAME` ne servent qu'à la création de la base. Les modifier ensuite dans `.env` ne change ni la base, ni `connect.inc.php`.

## Données et sauvegarde

| Volume | Contenu |
| :--- | :--- |
| `personnalisation` | `connect.inc.php` (dont la clé de chiffrement), images, CSS, documents, modules |
| `export` | Fichiers exportés |
| `db` | Base MySQL |

:::warning
`docker compose down` conserve les volumes, mais `docker compose down -v` les **supprime définitivement**.
:::

Pour sauvegarder la base et le dossier `personnalisation` :

```bash
docker compose exec -T db sh -c 'mysqldump --no-tablespaces -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' > grr.sql
docker compose exec -T grr tar -C /var/www/html -czf - personnalisation > personnalisation.tar.gz
```

Pour ajouter un fichier de configuration :

```bash
docker compose cp configperso.inc.php grr:/var/www/html/personnalisation/
docker compose restart grr
```

## Mise à jour

1. Faites une sauvegarde.
2. Récupérez les fichiers de la nouvelle version.
3. Lancez `docker compose up -d --build`.
4. Ouvrez `/installation/maj.php` et saisissez le [code de mise à jour](../mise-a-jour-depuis-version-greater-than-4/index.md#le-code-de-mise-à-jour) : `$gc_codeMaj` s'il est défini, sinon `DB_PASSWORD`.

## HTTPS

Le conteneur répond en HTTP. Placez devant lui un reverse proxy (Traefik, Caddy, Nginx…) qui gère HTTPS et transmet les en-têtes `Host`, `X-Forwarded-For` et `X-Forwarded-Proto`.

Indiquez l'adresse ou le réseau de ce proxy dans `GRR_TRUSTED_PROXY` (fichier `.env`), pour que GRR reconnaisse HTTPS et l'adresse réelle des visiteurs. Le port de GRR ne doit alors plus être joignable directement.

## Tâches automatiques

Dans l'administration, donnez au chemin complet de GRR la valeur `/var/www/html/` et définissez le mot de passe des tâches automatiques. Ajoutez ensuite cette ligne dans le cron de la machine hôte :

```
*/15 * * * * cd /chemin/vers/grr && docker compose exec -T -u www-data grr php verif_auto_grr.php MOT_DE_PASSE
```
