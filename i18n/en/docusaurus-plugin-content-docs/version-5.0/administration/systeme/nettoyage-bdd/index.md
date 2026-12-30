---
title: "Database cleanup"
sidebar_position: 4
---

This page allows many actions on the database. Caution: **these actions are irreversible and can have serious consequences.**

## Database management

### Database information

Number of records in each GRR table.

### Backing up the GRR database

:::tip
Make regular backups, especially before an update or a major configuration change. Also back up your entire server, and in particular the `personnalisation` folder (which contains the secret keys of `connect.inc.php`).
:::

**Start saving** creates a full backup file of the database, which can be used to restore it if necessary.

The modules' tables are included, provided that the module follows the [table naming](../../../developpement/modules/index.md#table-naming) convention (`_y_` for DEVOME modules, `_x_` for the others). The modules' files, in `personnalisation/modules`, must be backed up separately.

The content of some non-essential tables is not backed up, to keep the file small (connection logs, email logs…).

:::warning
If a message such as "Maximum execution time exceeded" appears a few moments after starting the backup, the backup has failed. Check that your backup file is complete.
:::

The backup can also be automated: see [Internal application](../application-interne/index.md). The [dashboard](../../tableau-de-bord/index.md) reports when the last backup is more than a month old.

### Restoring the GRR database

In the event of data loss or a problem with the database, this function returns it to the state of a backup. Select a file created with "Start saving".

:::warning
Restoring erases all the current data in the database. All logged-in users, including you, are logged out. Make a backup first and make sure you are the only person logged in.
:::

## Actions

**Validate all reservations awaiting moderation (without notification)**: all bookings awaiting moderation are accepted. No email is sent.

**Purge external accounts and associated reservations**: opens a page that lets you:
* **purge external accounts that have no privileges**;
* **purge external accounts and their bookings**;
* **clean the link tables** of user accounts (maintenance operation, normally unnecessary and with no effect on how GRR works).

Back up the database beforehand.

## Deleting before a date

Deletes items older than a given date:
* connection logs;
* email monitoring;
* reservation logs;
* bookings.

To delete bookings area by area, use [Delete by date](../../reservations/suppression-par-dates/index.md) instead.

## Deleting everything

Deletes all items, regardless of date:
* connection logs;
* email monitoring;
* reservation logs;
* school holiday calendar;
* public holiday calendar;
* calendar of days not available for booking;
* deleted bookings;
* bookings & reservation logs;
* users with the visitor status;
* users with the user status;
* groups.
