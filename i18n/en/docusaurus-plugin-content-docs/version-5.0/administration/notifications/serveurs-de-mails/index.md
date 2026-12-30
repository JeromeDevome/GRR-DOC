---
title: "Mail servers"
sidebar_position: 1
---

### Sending automated emails

In a number of cases (creation, modification or deletion of a booking, moderation…), GRR can automatically send emails to certain users. Tick the **option not to enable automated email sending** to disable all these emails.

:::note
Some hosting providers disable the sending of emails from their servers. In this case, use a remote SMTP server.
:::

### Outgoing mail server settings

Three choices:
* **Email sending is disabled**;
* **Use the "mail" method** (local mail server): if the function is disabled on the server, GRR says so; use the SMTP method instead;
* **Use the "smtp" method** (remote mail server).

**Sender email** and **sender name** of the automated emails.

#### SMTP server

* **SMTP server** and **port** of the SMTP server;
* **User** and **password**: leave the password empty to keep the current one; a checkbox lets you delete the saved password;
* **Encrypted connection**: empty, ssl or tls.

:::note
New in GRR 5: the SMTP password is encrypted in the database with the `$gx_cleSecrete` key from `personnalisation/connect.inc.php` (see [Installation](../../../installation-et-mise-a-jour/installation/index.md)). If this key changes, the password can no longer be decrypted and must be entered again: the [dashboard](../../tableau-de-bord/index.md) reports it.
:::

#### Advanced settings

For advanced users only:
* peer name verification (default: true);
* certificate chain depth (default: 3);
* allow self-signed certificates (default: false);
* verification of the SSL certificate used (default: true).

### Other options

**Test email**: sends a test email to check the configuration.

**Put the recipients in blind copy** when a message is addressed to several people. Notifications containing an [unsubscribe link](../personnalisation-mails/index.md#unsubscribe-link) are sent separately to each recipient.

**Enable email logging**: the emails sent by GRR are then visible in [Email monitoring](../suivi-des-mails/index.md).
