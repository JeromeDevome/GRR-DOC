---
title: "Email monitoring"
sidebar_position: 4
---

You can see all the emails sent by GRR (exportable in various formats). By default, GRR keeps 365 days of logs, in order to comply with the GDPR. This period can be changed in the `personnalisation/configperso.inc.php` file.

:::note
This feature is enabled in [Mail servers](../serveurs-de-mails/index.md), _Enable email logging_ option. If it is disabled, only past sendings are listed.
:::

The email logs contain:

* the date and time;
* the sender;
* the recipient;
* the subject;
* the message.

A notification containing an [unsubscribe link](../personnalisation-mails/index.md#unsubscribe-link) is sent separately to each recipient: it appears on one line per recipient.

:::warning
These logs are those of GRR and not those of the SMTP server: they only show that GRR tried (successfully or not) to send the email.
:::

The latest emails sent also appear in a widget of the [dashboard](../../tableau-de-bord/index.md).

You can clear the email log in _System > [Database cleanup](../../systeme/nettoyage-bdd/index.md)_.
