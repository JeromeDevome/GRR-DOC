---
title: "Internal application"
sidebar_position: 2
---

## REST API

:::note
New in GRR 5.
:::

The REST API allows applications (mobile application, internal tools…) to view the schedules and manage bookings **on behalf of a user, with that user's rights**. Each application obtains a token with the user's GRR login and password.

### Settings

* **Enable the REST API**; the API address is displayed (in the form `https://www.mysite.com/grr/api/v1`).
* **Token validity period** (in days, from 1 to 365; 30 by default).
* The number of **active tokens** is displayed.
* **Revoke all tokens on saving**: all applications will have to log in again.

:::warning
Only use the API over **HTTPS**: credentials and tokens are sent with the requests.
:::

### Usage

Data is exchanged in JSON. Dates are in ISO 8601 format (for example `2026-12-20T14:00:00+01:00` or `2026-12-20`).

**1. Obtain a token**:

```http
POST /api/v1/auth/token
Content-Type: application/json

{"login": "jsmith", "password": "••••••••", "device_name": "My application"}
```

The response contains the token (`token`), its type (`Bearer`), its expiry date and the user. After several failures, requests are temporarily refused.

**2. Call the API** with the header:

```http
Authorization: Bearer <token>
```

### Endpoints

| Method | Address | Purpose |
| :--- | :--- | :--- |
| GET | `/status` | API status (version, server time and time zone, multisite) |
| POST | `/auth/token` | Obtain a token |
| DELETE | `/auth/token` | Revoke the token in use |
| DELETE | `/auth/tokens` | Revoke all the user's tokens |
| GET | `/me` | Logged-in user |
| GET | `/me/entries` | The user's bookings (`from`, `to`) |
| GET | `/sites` | Sites |
| GET | `/areas` | Areas (`site_id` optional) |
| GET | `/areas/{id}` | One area |
| GET | `/areas/{id}/rooms` | Resources of an area |
| GET | `/areas/{id}/types` | Booking types of an area |
| GET | `/areas/{id}/extra-fields` | Additional fields of an area |
| GET | `/rooms/{id}` | One resource |
| GET | `/entries` | Bookings (`from`, `to`, `area_id`, `room_id`) |
| GET | `/entries/{id}` | One booking |
| POST | `/entries` | Create a booking |
| DELETE | `/entries/{id}` | Delete a booking (`series`: 0 = this booking, 1 = the whole series, 2 = this one and the following ones) |

For lists of bookings, the default period starts today and lasts 7 days; it is limited to 366 days.

**Create a booking**:

```json
{
  "room_id": 12,
  "start": "2026-12-21T09:00:00+01:00",
  "end": "2026-12-21T10:00:00+01:00",
  "name": "Team meeting",
  "description": "Optional text",
  "type": "A",
  "beneficiary": "jsmith",
  "extra_fields": {"3": "value"},
  "notify": true
}
```

`room_id`, `start`, `end` and `name` (80 characters maximum) are mandatory. `type` is the letter of the booking type, `beneficiary` the GRR login of the beneficiary (if the user has the right to book for others), `extra_fields` the values of the additional fields by identifier, and `notify` the sending of automated emails (true by default).

The same rules apply as in the interface: rights, conflicts, time limits, quotas, moderation…

## Automatic task execution method

Some GRR features require tasks to be run automatically: for example the deletion of unconfirmed provisional bookings, or the sending of a late notification when a resource has not been returned.

Two configurations are possible:

1. **The automatic task is triggered once a day when the first user logs in.**
   * Advantage: no configuration, native to GRR.
   * Drawback: without a visit, the script is not run.
2. **The automatic task is triggered by running the `verif_auto_grr.php` script**, to be scheduled on the server (cron job for example). In this case, fill in the **password** used to run the script and, if you use it as a cron job, the **full path** of the GRR installation folder.
   * Advantage: run automatically at the configured time.
   * Drawbacks: a task to configure on the server, extra maintenance in the event of a change.

:::warning
Option 2 is not available in the MyGRR offer.
:::

## Running the backup automatically

:::note
MyGRR Cloud: the servers are backed up automatically every day.
:::

An automatic database backup can be triggered by running the `admin/admin_save_mysql.php` script, for example with a cron job.
To enable this feature, define a password. For example, if the password is `jamesbond007`, the address http://my-site.com/grr/admin/admin_save_mysql.php?p_mdp=jamesbond007 triggers the backup.

Choose a complex password, with letters, digits and special characters. A checkbox lets you **delete the saved password**, which disables the automatic backup.

Manual backups and restores are done in [Database cleanup](../nettoyage-bdd/index.md).

To write an application that uses the API (response format, error codes, examples), see [Development > REST API](../../../developpement/api-rest/index.md).
