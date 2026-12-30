---
title: "Access to GRR"
sidebar_position: 1
---

The administrator can choose between two types of access to GRR, in _Administration > General settings > Access and rights_:

* **Free access for viewing:** there is no need to log in to view the booking schedule. Anyone has the same possibilities as a logged-in "visitor". GRR is then freely accessible: your resources and bookings are visible to everyone. Login is still required to book or to modify a booking.
* **Access with authentication _(default)_:** users must log in to access the site, even just to view bookings.

The administrator can also restrict user logins (except for administrators) in _Administration > Authentication > Settings_ (see [Login settings](../../administration/authentification/reglages/index.md)):
* **IP:** a list of IP addresses, private or public depending on whether GRR is hosted locally or in the cloud;
* **Times:** a time range outside which login is not allowed;
* **Disabling logins:** disables logins for all users;
* **Blocking after failures:** after a number of failed logins, the login is temporarily blocked from the IP address the failures came from.

Depending on the settings, the login page can also offer:
* an **account creation request**;
* a **password reset** by the user;
* links to external pages or sites (see [Miscellaneous pages](../../administration/apparence/pages-divers/index.md));
* the [T&C](../../administration/apparence/cgu/index.md) page.

Finally, access can go through a directory or an external authentication service (LDAP, CAS SSO, IMAP…): see [Authentication](../../administration/authentification/index.md).
