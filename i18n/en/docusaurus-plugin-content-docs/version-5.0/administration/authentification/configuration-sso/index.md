---
title: "SSO configuration"
sidebar_position: 3
---

GRR can work with a single sign-on (SSO) service.

### a) SSO environment

Choose the environment:
* do not enable SSO support;
* **CAS** (Central Authentication Service) environment;
* **Lemonldap** environment;
* **HTTP authentication**.

:::note
The **Lasso** environment (ID-FF 1.2 or SAML 2.0) has been removed in GRR 5. For SAML, use HTTP authentication with an Apache module such as `mod_auth_mellon`.
:::

Depending on your choice, the corresponding settings are displayed. For each environment, enabling it means choosing the **default status of imported users** (visitor or user) the first time they log in.

### b) CAS settings

* **CAS server**: address of your SSO server (IP or name, in the form name.of.the.server.com);
* **Port**: CAS port (often 8443);
* **Root**: can be empty or a string (often `cas`);
* **CAS protocol version**.

If the server hosting GRR is behind a proxy, it may be necessary to fill in the **IP address** and **port** of the proxy server.

CAS options:
* redirect an unauthenticated user to the GRR home page rather than to the CAS portal;
* **CAS attributes** to match with the GRR fields (last name, first name, email, language, position code and label): the CAS server must also be configured to send them;
* display the [SSO matches](../correspondances-sso/index.md) interface (user's position → GRR status).

### c) HTTP authentication

Enter the fields to use for the user's last name, first name and email. You can also **bind a status to a domain name**: new users whose email address belongs to this domain (example: `my-domain.com`) receive the chosen status.

### d) Miscellaneous settings

* hide the "Log out" link in the banner for people authenticated through SSO;
* prevent external users from changing their last name, first name and email in GRR;
* display a "Home portal" link in the banner to the address entered.
