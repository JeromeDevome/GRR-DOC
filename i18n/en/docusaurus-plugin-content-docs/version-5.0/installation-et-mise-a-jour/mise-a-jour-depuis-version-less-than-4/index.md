---
title: "Update - From version < 4"
sidebar_position: 3
---

:::note
The update does not apply to the MyGRR offer: the whole service is included in the offer.
:::


# 1 - Introduction

This page explains how to update GRR from a 1.X.X, 2.X.X or 3.X.X version to the latest version.
If you already have version 4, follow the simplified procedure [Update - From version >= 4](../mise-a-jour-depuis-version-greater-than-4/index.md).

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

Check that your server is compatible with the latest version of GRR: [2.1 Prerequisites](../installation/index.md#21---server) (PHP 8.3 minimum, Apache `mod_rewrite` module).

# 3 - Update

## 3.1 - Retrieving the customised files

:::note
Since GRR 1.7, all files with the ".inc" extension have been renamed with the ".inc.php" extension.
:::

Retrieve the following files from the `include` folder on your server:
* connect.inc.php
* config.inc.php
* config_ldap.inc.php (if you have configured the LDAP connection)

As well as the entire `images` folder.

:::warning
Since GRR 4.0, modifying the `config.inc.php` file is not recommended: create a `configperso.inc.php` file instead, so as not to lose your changes at each update.
:::

If you modified the `config.inc.php` file, create a `configperso.inc.php` file and copy into it the settings specific to your configuration, from your old file.
Depending on how old your version is, many settings of the old `config.inc.php` have become obsolete, because they can now be set in the GRR interface.

The settings that remain have new names in version 5: they all start with `$gc_`. Rename them as described in [step 3.3 of the procedure from version 4](../mise-a-jour-depuis-version-greater-than-4/index.md#33---variables-in-configpersoincphp-upgrading-to-version-5), otherwise they are ignored.

## 3.2 - Updating the files

Delete all the GRR files from the server. _(Delete rather than overwrite, so as not to leave unused files that may contain vulnerabilities.)_
Transfer the files downloaded in step 2 to your server, not forgetting the `.htaccess` file at the root.

Put the following files back in the `personnalisation` folder:
* connect.inc.php
* config_ldap.inc.php (if you have configured the LDAP connection)
* configperso.inc.php (if you have changes)

:::warning
If your file dates from before version 1.9.7, it must be renamed "connect.inc.php" instead of "connect.inc".
:::

Then add the application's secret key to `connect.inc.php`, as described in step 3.2 of [the procedure from version 4](../mise-a-jour-depuis-version-greater-than-4/index.md).

:::note
The images will have to be imported again later through the administration.
:::


## 3.3 - Updating the database

Open your GRR in a browser: you are redirected to the update page. If not, open the address http://www.mysite.com/grr/installation/maj.php _(to be adapted)_.

Enter the **update code**, start the update and check the result. Non-critical errors can be ignored.

The code is the value of `$gc_codeMaj` (`personnalisation/configperso.inc.php`) if it is defined, otherwise the database password: see [The update code](../mise-a-jour-depuis-version-greater-than-4/index.md#the-update-code).

The update is complete.

## 3.4 - Images

Add all the images again (logo, resources…) through the administration.

## 3.5 - Security

For security reasons, delete the `installation` folder from the server.
