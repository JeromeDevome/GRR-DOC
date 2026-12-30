---
title: "Settings"
sidebar_position: 1
---

_Authentication > Settings_ page. It takes over the old "Security / Connections" tab and the appearance of the login page.

## Access and rights

**Disable connections**: login becomes impossible for users, except administrators, and logged-in users are automatically logged out. If login is not required to view the site, viewing is still possible.

**Restriction of connections via IP address**: limits user logins (except for administrators) to certain IP addresses. If GRR is hosted outside your premises, enter a public IP; otherwise, the internal IPs. Separate the addresses with semicolons.

**Login times**: restricts login to a time range (HH:MM format). Leave empty for no restriction. Administrators are not affected.

**Maximum inactivity time** (in minutes): period of inactivity after which a user is automatically logged out (60 minutes by default).

**Disconnection URL**: after logging out, the browser is redirected to this address. If the field is empty, the user is directed to the home page or to the logout page, depending on the GRR access settings.

### Blocking after several failures

:::note
New in GRR 5.
:::

**Number of failed logins before blocking** (5 by default, 0 = no blocking) and **blocking duration** (in minutes, from 1 to 1440; 15 by default).

After this number of failed logins (local database, LDAP, IMAP), the login is blocked for the specified duration, **only from the IP address the failures came from**: the user can still log in from another address.

## Appearance

**Login page template**:
1. **Centred**: GRR's historical style, simple and uncluttered;
2. **Right-aligned**: modern and professional style.

**Headline** and **warning message** of the login page.

Whether or not to display the **logo** and the **name of the organisation**, and **login page image** ("Right-aligned" template only).

## Account creation request

Allows people who are not logged in to request the creation of an account, through a link on the login page. They fill in their last name, first name, email and password once. The user manager or administrator then approves the request or not, assigning a login and a status (see [Account requests](../../utilisateurs/demandes-de-compte/index.md)).

:::warning
Enable email sending: otherwise, the user will not be able to receive their login.
:::

**Format of the suggested login**: NOM, NOM.PRENOM, NOMPRENOM, PRENOM, P.NOM, PNOM, PR.NOM, PRENOM.NOM, PRENOMNOM or email (NOM = last name, PRENOM = first name). The manager can change it before approving.

**Default status**: visitor or user. The manager chooses at approval time and can still change it afterwards.

**Use the captcha**: limits requests from bots; unnecessary on a server that is not open to the internet.

## Password reset

:::note
New in GRR 5.
:::

**Password reset by the user**: allows active local users to reset their own password from the login page. A link with a limited lifetime, which can only be used once, is sent to the email address of their account (see [My account](../../../utilisation/mon-compte/index.md)).

Conditions:
* email sending must be configured;
* the GRR address ("Exact address (URL) of GRR" in the [general settings](../../parametrage-general/index.md)) must be filled in.

The user enters their login; if the **The email address must be unique** option is enabled in the [account settings](../../utilisateurs/reglages-des-comptes/index.md), they can also enter their email address.

**Link validity period** (in minutes, from 5 to 1440; 60 by default).

**Use the captcha**.

A link leads to the template of the reset email, in [Email customisation](../../notifications/personnalisation-mails/index.md).

## Password rules

The password complexity rules are set in [Users > Account settings](../../utilisateurs/reglages-des-comptes/index.md).
