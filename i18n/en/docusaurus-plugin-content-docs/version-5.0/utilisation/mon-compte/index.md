---
title: "My account"
sidebar_position: 5
---

The "Manage my account" link in the banner gives access to the user's account. What can be changed depends on the permissions given by the administrator (see [Account settings](../../administration/utilisateurs/reglages-des-comptes/index.md)).

### My account

* **Identity**: login and status (cannot be changed), last name and first name.
* **Contact details**: email, mobile phone, landline phone.
* **Changing password**: the old password is required. The conditions to meet (length, lowercase letters, uppercase letters, digits, special characters, common passwords forbidden) are displayed and checked as you type. Not available for external accounts (LDAP, SSO…).
* **Display preferences**: type of display for lists of areas and resources, default site, area and resource, theme (including the dark theme), language. The "Default values" button restores the administrator's choices.

### My bookings

List of the user's bookings, including those that have been deleted. The administrator can hide this page.

### My connections

History of the user's logins. The administrator can hide this page.

### Forgotten password

:::note
New in GRR 5. To be enabled in _Administration > Authentication > Settings_.
:::

The "Forgot your password?" link on the login page allows an active local user to reset their own password:
1. they enter their login (or their email address, if email addresses are unique);
2. they receive an email containing a single-use link with a limited lifetime;
3. they choose their new password.

For security reasons, the page always says that an email has been sent, even if no account matches.

### Unsubscribing from email notifications

:::note
New in GRR 5.
:::

Booking notifications and the weekly reminder contain an "Unsubscribe from email notifications" link (unless the administrator has removed it). Click it, then confirm: there is no need to log in.

Emails related to your account, such as the password reset, are still sent. To receive notifications again, contact the site administrator.

### Account creation request

If the administrator has enabled it, the login page offers a link to request the creation of an account. The requester fills in their last name, first name, email, phone number, a comment and their password. A user manager then approves or rejects the request (see [Account requests](../../administration/utilisateurs/demandes-de-compte/index.md)).
