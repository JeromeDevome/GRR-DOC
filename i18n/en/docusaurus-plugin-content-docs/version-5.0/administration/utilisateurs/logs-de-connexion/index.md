---
title: "Connection logs"
sidebar_position: 5
---

### Users currently logged in

You can see the users who are currently logged in. You can send them an email or log them out (for example before maintenance).

### Connection log

The log of all connections can be exported in various formats. By default, GRR keeps 365 days of connection logs, in order to comply with the GDPR. This period can be changed in the `personnalisation/configperso.inc.php` file.

The connection logs contain:
* the name of the user;
* the session start date;
* the session end (maximum);
* the IP address;
* the browser used;
* the referring URL.

In the log:
- dates in red mark users who were automatically logged out after too long a period of inactivity;
- lines in green mark users who are currently logged in (this may correspond to a closed connection where the user did not log out properly);
- lines in black indicate a session that was closed normally.

:::note
You can disable logins at any time (_Authentication > Settings > Disable connections_): users, except administrators, can no longer log in, and those who are logged in are logged out.
:::

You can clear the connection log in _System > [Database cleanup](../../systeme/nettoyage-bdd/index.md)_.
