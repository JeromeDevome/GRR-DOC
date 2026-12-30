---
title: "Update - From version >= 4"
sidebar_position: 2
---

:::note
The update does not apply to the MyGRR offer: the whole service is included in the offer.
:::


# 1 - Introduction

This page explains how to update GRR from a 4.X.X version to the latest version.
If you have an older version, follow the procedure [Update - From version < 4](../mise-a-jour-depuis-version-less-than-4/index.md).

It is strongly recommended to update GRR regularly. Updates may include new features, fixes, security patches and, unfortunately, bugs.

You can skip versions: there is no need to install the intermediate versions. Once the database has been updated, going back to an earlier version is not recommended.

In any case, neither the developers nor DEVOME are responsible for any malfunction or damage that may result.

:::warning
Before starting, make a full backup of your files and of the SQL database.
:::


# 2 - Prerequisites

Download the latest version of GRR from GitHub: [https://github.com/JeromeDevome/GRR/releases](https://github.com/JeromeDevome/GRR/releases)

:::warning
Using "Pre-release" versions on a production server is not recommended.
:::

Check that your server is compatible with the latest version of GRR: [2.1 Prerequisites](../installation/index.md#21---server).

:::warning[Upgrading from version 4 to version 5]
* PHP **8.3** minimum is required.
* The Apache **`mod_rewrite`** module must be active and the `.htaccess` files taken into account.
* The `var` directory must be writable.
* The variables in `personnalisation/configperso.inc.php` have new names: they [must be renamed](#33---variables-in-configpersoincphp-upgrading-to-version-5).
* A [code](#the-update-code) is required to update the database.
* **Lasso** SSO authentication (SAML / Liberty) has been removed: the installations concerned go back to local authentication. Before updating, make sure you have a local administrator account, then use [HTTP authentication](../../administration/authentification/configuration-sso/index.md).
* Modules written for GRR 4 must be checked: their forms must send the CSRF token, otherwise they are rejected (see [Development > Modules](../../developpement/modules/index.md)).
:::

**Disable external modules before the update**, in the administration of your current version (_General configuration > Modules_), and note which ones were active. A module that is incompatible with the new version can block every GRR page, including the login page. The modules' data is kept.

Also temporarily remove those enabled in `personnalisation/configperso.inc.php` (`$modulesActifs`).

:::note
If a module adds a check at login, such as two-factor authentication, this check no longer applies while the module is disabled.
:::

# 3 - Update

## 3.1 - Updating the files

Delete all the GRR files from the server **except the "personnalisation" folder**. _(Delete rather than overwrite, so as not to leave unused files that may contain vulnerabilities.)_

Then transfer the files downloaded in step 2 to your server, not forgetting the `.htaccess` file at the root.


## 3.2 - Secret keys (upgrading to version 5)

GRR 5 uses two keys that are specific to each installation. A new installation creates them automatically, but an update from version 4 does not: add the following lines to `personnalisation/connect.inc.php`, with two **different** random values:

```php
$appSecret = "random_value_1";
$gx_cleSecrete = "random_value_2";
```

* `$appSecret` is the application's secret key, required by the pages served by Symfony. You can also define the `APP_SECRET` environment variable on the server (for example `SetEnv APP_SECRET ...` in the Apache VirtualHost), which takes precedence.
* `$gx_cleSecrete` (32 characters minimum) encrypts the configuration passwords (SMTP server, LDAP directory). Without it, these passwords remain stored in clear text and the [dashboard](../../administration/tableau-de-bord/index.md) reports it.

Generate each value with the command `php -r "echo bin2hex(random_bytes(32));"` (64 hexadecimal characters).

:::warning
Do not reuse the value from another installation or a sample value. Once the passwords are encrypted, do not change `$gx_cleSecrete`: they could no longer be read and would have to be entered again.
:::


## 3.3 - Variables in configperso.inc.php (upgrading to version 5)

If you do not have a `personnalisation/configperso.inc.php` file, go to the next step.

In version 5, configuration options start with `$gc_`. The old names are no longer recognised: rename each variable in your file.

:::warning
GRR displays **no message** for a variable that still has its old name: your setting is ignored and the default value applies. Check the security options in particular, such as `$forcer_MAJ` or `$upload_Module`.
:::

| Old name | Rule | Examples |
| :--- | :--- | :--- |
| Starts with `$gc` without an underscore | `$gc` becomes `$gc_` | `$gcDossierImg` → `$gc_DossierImg`<br/>`$gcTailleMaxDocResa` → `$gc_TailleMaxDocResa` |
| Starts with `$g` followed by a capital letter | `$g` becomes `$gc_` | `$gRecherche_MAJ` → `$gc_Recherche_MAJ`<br/>`$gWarningBackup` → `$gc_WarningBackup`<br/>`$gMaxMail` → `$gc_MaxMail` |
| Other names | Add `gc_` after the `$` | `$forcer_MAJ` → `$gc_forcer_MAJ`<br/>`$upload_Module` → `$gc_upload_Module`<br/>`$modulesActifs` → `$gc_modulesActifs`<br/>`$sso_restrictions` → `$gc_sso_restrictions`<br/>`$menuAdminComplNiv1` → `$gc_menuAdminComplNiv1` |

Names are case-sensitive. The full list of options is in `include/config.inc.php`, which you can read but should not modify.

* The `$motDePasseConfig` option no longer exists: delete it.
* Exception: `$correct_diff_time_local_serveur` keeps its name.
* Do not rename the variables in `connect.inc.php` (`$dbHost`, `$dbUser`, `$table_prefix`…).
* Modules and custom developments that use the old names must also be adapted: see [global variable prefixes](../../developpement/codification/index.md#global-variable-prefixes).


## 3.4 - Updating the database

Open your GRR in a browser: you are redirected to the update page. If not, open the address http://www.mysite.com/grr/installation/maj.php _(to be adapted)_.

Enter the **update code**, start the update and check the result. Non-critical errors can be ignored.

The update is complete.

### The update code

New in GRR 5: updating the database requires a code, so that a visitor cannot start the update in your place.

| Situation | Code to enter |
| :--- | :--- |
| `$gc_codeMaj` is defined in `personnalisation/configperso.inc.php` | This value |
| `$gc_codeMaj` is not defined | The database password (`$dbPass` in `personnalisation/connect.inc.php`) |
| Neither is defined | None, but the update is only possible from the server itself (`localhost`) |

To choose your own code, add this line to `personnalisation/configperso.inc.php` (create the file if it does not exist, starting with `<?php`):

```php
$gc_codeMaj = "your code";
```

:::tip
Without HTTPS, the code travels over the network in clear text. A dedicated code avoids exposing the database password.
:::

:::warning
If GRR is behind a proxy installed on the same server and the database password is empty, define `$gc_codeMaj`: otherwise all visitors could be considered local.
:::

### Forcing an update

If an update went wrong, it can be replayed from an older version, with the "Forcer MaJ" link on the `maj.php` page or at the address `installation/maj.php?forcemaj=<database version>`. The code is then **always** required, even from `localhost`.

:::warning
Some steps recreate tables and may erase data: make a backup before forcing an update.
:::

To disallow this, add `$gc_forcer_MAJ = 0;` to `personnalisation/configperso.inc.php`.


## 3.5 - After the update

* For security reasons, delete the `installation` folder from the server.
* The settings have been reorganised in version 5: browse the new administration menu, in particular the settings pages of each theme (see [Administration](../../administration/index.md)).
* Check the [dashboard](../../administration/tableau-de-bord/index.md): the "Issues" widget reports the points to correct (missing secret key, installation folder still present…).
* Check [email sending](../../administration/notifications/serveurs-de-mails/index.md) with a test email.
* Files attached to bookings can no longer be opened through their direct address: old links copied into an email or a document no longer work. Files are downloaded from the booking details page.
* Update your [modules](../../administration/systeme/modules/index.md), then re-enable them **one by one**, checking that GRR works after each one. If a module blocks GRR, rename its folder in `personnalisation/modules`: it will no longer be loaded.
* The import of French school holidays is no longer built into GRR: it is available as a [module](../../administration/systeme/modules/index.md).
