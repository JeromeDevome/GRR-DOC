---
title: "General settings"
sidebar_position: 2
---

**General** menu of the administration (general administrator only).

:::note
In GRR 5, this page takes over part of the old "General configuration". The other settings have moved to the themes concerned:

| Old tab (4.x) | New location (5.0) |
| :--- | :--- |
| Content | General, and [Reservations > Settings](../reservations/reglages/index.md) (start and end dates, calendars) |
| Appearance | General (theme, language), [Reservations > Settings](../reservations/reglages/index.md) (schedule display) and [Authentication > Settings](../authentification/reglages/index.md) (login page) |
| Access and rights | General (access to GRR), [Reservations > Settings](../reservations/reglages/index.md), [Search and reports](../reservations/recherche-et-rapports/index.md), [Account settings](../utilisateurs/reglages-des-comptes/index.md) |
| Interactivity | General (email links), [Reservations > Settings](../reservations/reglages/index.md) (pop-ups), [System > Internal application](../systeme/application-interne/index.md) (automatic tasks) |
| Features | [Reservations > Settings](../reservations/reglages/index.md), [Authentication > Settings](../authentification/reglages/index.md) (account creation) |
| Security / Connections | [Authentication > Settings](../authentification/reglages/index.md), [Account settings](../utilisateurs/reglages-des-comptes/index.md) (password), [System](../systeme/index.md) (backup) |
| Modules | [System > Modules](../systeme/modules/index.md), [Structure](../structure/index.md) (multisite), [Reservations > Settings](../reservations/reglages/index.md) (cycle days) |
:::

### Access and rights

**It is mandatory to connect to access the site** _(default)_: if this is not the case, everyone can view the bookings, but login is still required to book or modify (see [Access to GRR](../../les-utilisateurs/acces-a-grr/index.md)).

**Redirect users to HTTPS**: redirects http addresses to https. The server must be configured to accept HTTPS before this option is enabled. It is preferable to make this redirection in the web server configuration.

**Sites allowed to display GRR in a frame (iframe)**: leave empty to forbid the display of GRR in a frame on another site (protection against clickjacking). Otherwise, enter the addresses of the allowed sites, separated by a space, for example `https://www.my-site.com https://*.my-site.com`.

:::warning
`*` allows all sites: there is then no protection at all against clickjacking.
:::

### General configuration

**Name of the organisation**: displayed in various places (login page, banner…).

**Exact address (URL) of GRR**: used in emails (link to the booking, password reset…). For maximum compatibility, it should end with a "/" (example: `https://devome.com/GRR/`).
Tick **the option to use the address above for certain links** (in particular the "printable version" links); otherwise, GRR tries to determine the site address itself.

**Last name and first name of the site manager**: used for the contact page.

**Email address of the site manager** and **email address of technical support**: to enter several addresses, separate them with semicolons (example: `example1@devome.com;example2@devome.com`).

**Time zone**:

:::note
New in GRR 5.
:::

Time zone in which booking dates and times are expressed. By default, GRR uses the one from `config.inc.php`. GRR's current time is displayed so that you can check it.

### Appearance

**Choice of a logo**: the supported formats are png, jpg and gif.

**Personalised message**: displayed just below the top banner; it can contain formatted text, images and colours.

**Available languages**: languages offered to users. GRR 5 is available in 12 languages: French (with the Belgium, Canada, Switzerland and Luxembourg variants), English, German, Spanish, Italian, Portuguese, Greek, Polish, Dutch, Danish, Finnish and Swedish.

#### Choosing the default display settings

These settings apply to users who have not chosen their own display settings.

**Select style/theme**: several colour themes, including a dark theme and a high-contrast theme. The custom theme is configured in [Appearance > Colour management](../apparence/gestion-des-couleurs/index.md).

**Choice of the default language**: among the available languages.

The **Synchronisation** button applies these settings to users who have already been created.

### Configuring email links

* **Use the email form**: clicking an "email link" displays a form used to send an email to the recipient(s) without disclosing their address.
* **Use "mailto" tags**: clicking an "email link" opens the user's email software with the recipient already filled in (the addresses then appear in clear text, but an encoding limits their harvesting by bots).

### Custom texts

GRR uses language files for its display. You can replace the official labels with your own texts, without modifying the GRR files, in the `personnalisation/langue` folder:
* `lang_subst.<language>.php` for the whole of GRR (for example `lang_subst.en-gb.php`);
* `lang_subst_<area id>_<language>.php` for one area only.
