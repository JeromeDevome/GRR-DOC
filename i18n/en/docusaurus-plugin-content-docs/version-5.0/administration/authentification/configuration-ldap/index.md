---
title: "LDAP configuration"
sidebar_position: 2
---

:::note
MyGRR Cloud: for the security of your network, the LDAP connection is not available.
:::

You can log in to GRR by authenticating against an LDAP directory. LDAP (Lightweight Directory Access Protocol) is a protocol used to query a directory containing information about users (name, login, email…).

The "LDAP Configuration" page is used to enable and configure LDAP authentication. When it opens, GRR checks that PHP has LDAP support. If not, a message warns the administrator, who cannot go any further.

To enable LDAP, choose the default status of users coming from the directory ("user" or "visitor").

Once LDAP is enabled, configure the `config_ldap.inc.php` file in the `personnalisation` folder, preferably with the wizard accessible from this page (the folder must be writable). The wizard tests the connection to the directory.

:::note
Since GRR 5, the directory connection password is stored encrypted in `config_ldap.inc.php`, with the `$gx_cleSecrete` key from `connect.inc.php`. If this key changes, enter the password again: the [dashboard](../../tableau-de-bord/index.md) reports it.
:::

To assign a status according to the user's position in the directory, see [SSO matches](../correspondances-sso/index.md).
