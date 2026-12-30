---
title: "IMAP configuration"
sidebar_position: 4
---

:::note
MyGRR Cloud: feature not available at the moment.
:::

You can log in to GRR by authenticating with an IMAP or POP3 mail account. The PHP IMAP functions must be available on the server; otherwise, the page says so and configuration is impossible.

To enable it, choose the **default status** of users ("user" or "visitor"), or disable IMAP/POP authentication.

Settings:
* **IMAP/POP domain name**;
* **IMAP/POP server address** and **port number** (IMAP: 143, secure IMAP: 993, POP3: 110, secure POP3: 995);
* **IMAP or POP**;
* **SSL**: use SSL or not, or force STARTTLS;
* **Certificate**: validate the server certificate (default) or not (necessary if the server uses a self-signed certificate).

A **connection test** lets you check the configuration with a login and a password.

**Note:** IMAP/POP authentication does not make it possible to retrieve the user's information (last name, first name…): users are invited to complete their profile the first time they log in.
