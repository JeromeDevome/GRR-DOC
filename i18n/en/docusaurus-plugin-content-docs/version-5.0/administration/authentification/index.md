---
title: "Authentication"
sidebar_position: 10
---

The **Authentication** menu contains:

* [Settings](reglages/index.md): login restrictions, blocking after failures, login page, account creation, password reset;
* external connections: [LDAP](configuration-ldap/index.md), [SSO](configuration-sso/index.md), [IMAP](configuration-imap/index.md) (and [Azure AD](configuration-azure-ad/index.md), [Okta](configuration-okta/index.md) on the MyGRR offer);
* [SSO matches](correspondances-sso/index.md), if the option is enabled.

## External connections

**GRR** can be connected to another solution to manage authentication.

Once a connector is correctly configured, two types of users coexist:
* users managed directly by GRR, in its local database;
* users coming from the directory or the external service.

Each user record shows its authentication type ("local" or "external"):
* an "external" user cannot change their password in GRR (it is not stored there);
* the administrator can change all the settings of an "external" user as for a "local" user, except the password;
* the administrator can change an "external" user into a "local" user;
* GRR does not write any data to third-party directories: read-only access is sufficient.

In practice, when a user logs in to GRR with a login and a password:
* GRR checks whether a user with this login exists in its database;
* if so, the user is logged in;
* if not, this is their first login: GRR creates the "external" user, trying to import their name and email address. The password is left empty. The status ("user" or "visitor") is the default one defined in the connector configuration, or the one from the [SSO matches](correspondances-sso/index.md). The administrator can then change these settings case by case.

:::note
If a "local" user already exists with the same login, the import does not take place and the login fails.
:::

Once logged in, the "external" user is treated like any other, with the GRR session: the connector is only queried at login time. The settings used in GRR (default display, last name, first name, email…) are those of GRR.
