---
title: "Installation with Docker"
sidebar_position: 1.5
---

:::note
Docker is optional: the [standard installation](../installation/index.md) is still possible. This page is intended for people who already know Docker.
:::

## Installation

From the root of the GRR files:

1. Copy the configuration template with `cp docker/env.example .env`, then fill in `DB_PASSWORD` in `.env`.
2. Run `docker compose up -d --build`.
3. Open `http://localhost:8080/installation/install_mysql.php` and follow the wizard:
   * the server address (`db`) and the user are suggested; enter the `DB_PASSWORD` password;
   * choose the existing database `grr`, without creating a new one;
   * correct the suggested GRR address (URL), which does not contain the port and always starts with `https://`.

:::warning
Complete the wizard before making the site accessible from outside.
:::

`DB_PASSWORD`, `DB_USER` and `DB_NAME` are only used to create the database. Changing them later in `.env` changes neither the database nor `connect.inc.php`.

## Data and backup

| Volume | Content |
| :--- | :--- |
| `personnalisation` | `connect.inc.php` (including the encryption key), images, CSS, documents, modules |
| `export` | Exported files |
| `db` | MySQL database |

:::warning
`docker compose down` keeps the volumes, but `docker compose down -v` **permanently deletes them**.
:::

To back up the database and the `personnalisation` folder:

```bash
docker compose exec -T db sh -c 'mysqldump --no-tablespaces -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' > grr.sql
docker compose exec -T grr tar -C /var/www/html -czf - personnalisation > personnalisation.tar.gz
```

To add a configuration file:

```bash
docker compose cp configperso.inc.php grr:/var/www/html/personnalisation/
docker compose restart grr
```

## Update

1. Make a backup.
2. Get the files of the new version.
3. Run `docker compose up -d --build`.
4. Open `/installation/maj.php` and enter the [update code](../mise-a-jour-depuis-version-greater-than-4/index.md#the-update-code): `$gc_codeMaj` if it is defined, otherwise `DB_PASSWORD`.

## HTTPS

The container responds over HTTP. Place a reverse proxy (Traefik, Caddy, Nginx…) in front of it to handle HTTPS and forward the `Host`, `X-Forwarded-For` and `X-Forwarded-Proto` headers.

Set the address or network of this proxy in `GRR_TRUSTED_PROXY` (`.env` file), so that GRR recognises HTTPS and the real address of visitors. The GRR port must then no longer be directly reachable.

## Automatic tasks

In the administration, set the full path of GRR to `/var/www/html/` and define the password for automatic tasks. Then add this line to the cron of the host machine:

```
*/15 * * * * cd /path/to/grr && docker compose exec -T -u www-data grr php verif_auto_grr.php PASSWORD
```
