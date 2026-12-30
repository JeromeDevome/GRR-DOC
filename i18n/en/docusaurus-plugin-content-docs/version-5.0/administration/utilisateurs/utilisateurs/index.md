---
title: "Users"
sidebar_position: 2
---

A user is a personal account used to log in to GRR.

For each user, the list shows their login, name, status and [privileges](../../../les-utilisateurs/fonctionnalites-et-droits-associes/index.md). A **bulk action** lets you activate, deactivate or delete several users at once.

### Creating accounts

There are several ways to create accounts.

#### a) Manual addition
You add users one by one ("Add a user").

Advantages: quick and simple for a few users; configuration per user.
Drawback: slow for a large number of users.

#### b) Importing a file
You import a CSV file containing the accounts to create or modify, in GRR standard or eLycée format (see [Import](../../reservations/importer/index.md)).

Advantage: quick for many users, especially if you already have a list.
Drawbacks: file handling; no benefit for a few accounts.

#### c) Account creation request
People request an account themselves from the login page; a manager approves the request (see [Requests](../demandes-de-compte/index.md)).

#### d) External connections
If you have a directory or an authentication service supported by GRR, accounts are created at the first login (see [Authentication](../../authentification/index.md)).

Advantage: users are created automatically.
Drawback: a single default status (unless SSO matches are used).

### User information

#### Basic settings

**Login**: unique, used in particular to log in. It cannot be changed. Spaces are not allowed.

**Last name** and **First name**: identify the user.

**Email**: allows automated emails to be sent.

**Mobile phone** and **Landline phone** _(new in GRR 5)_.

**Status**: visitor, user, user manager or administrator. See [Statuses & Roles](../../../les-utilisateurs/statuts-and-roles/index.md).

**State**: active / inactive, to allow login or not. By default, the user is active.

**Authentication**: local (GRR database) or external (SSO, LDAP…). Choose "external" if the user logs in through an external connection: this lets you create their account before their first login in order to give them their rights.

**Password**: only for local authentication. The [password rules](../reglages-des-comptes/index.md) are displayed and checked as you type. If you leave the fields empty when modifying, the password is not changed.

**User must change password on next connection**: only for local authentication.

**Send the user an account creation email** _(new in GRR 5)_: notifies the user that their account has been created. The email template is customised in [Email customisation](../../notifications/personnalisation-mails/index.md) ("Account creation").

**Disable email sending to this user**: the user no longer receives booking notifications or the weekly reminder. This option is enabled automatically when they unsubscribe from an email _(new in GRR 5)_; untick it to subscribe them again. See [Unsubscribe link](../../notifications/personnalisation-mails/index.md#unsubscribe-link).

**Groups**: a user can belong to several [groups](../groupes/index.md).

**Comment**: visible only to user managers and administrators.

#### Display settings

Type of display for lists of areas and resources, default site, area and resource, theme and language. When created, the user inherits the default display settings from the [general settings](../../parametrage-general/index.md).

#### List of the user's privileges

At the bottom of the record, the list of the user's privileges (administration of sites or areas, management of resources, restricted access, automated emails).

### Purging accounts

External accounts without privileges, and possibly their bookings, can be purged from [System > Database cleanup](../../systeme/nettoyage-bdd/index.md).
