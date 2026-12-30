---
title: "Installation"
sidebar_position: 1
---

:::note
Installation does not apply to the MyGRR offer: the whole installation is included in the offer.
:::


# 1 - Downloading GRR

To get the latest version of GRR, download the archive from GitHub: [https://github.com/JeromeDevome/GRR/releases](https://github.com/JeromeDevome/GRR/releases)

:::warning
Using "Pre-release" versions on a production server is not recommended. Do not use the code from the GitHub branches directly either: it may contain developments that are still being tested.
:::


# 2 - Prerequisites

## 2.1 - Server

GRR runs on a web server with PHP and MySQL. We will not detail their installation, which varies depending on the server. Allow at least 200 MB of disk space for the GRR code. Processor and memory requirements depend on the number of users.


| GRR version          | Service | Min & Max        |
| :------------------- | :-----: | ---------------: |
| `>= 4.0 and <= 4.2`  | PHP     | 7.2.5 to 8.1.X   |
|                      | SQL     | 5.4 to 5.7       |
| `>= 4.3 and <= 4.4`  | PHP     | 7.2.5 to 8.3.2   |
|                      | SQL     | 5.4 to 8.4       |
| `>= 4.5 and <= 4.6`  | PHP     | 8.1.0 to 8.3     |
|                      | SQL     | 5.4 to 8.4       |
| `>= 5.0`             | PHP     | 8.3.0 to 8.6     |
|                      | SQL     | 5.4 to 9.6       |

**The following PHP modules are required for GRR to work properly:**
* php-dom (often provided with php-xml)
* php-fileinfo
* php-gd
* php-intl
* php-mbstring
* php-mysqli
* php-mysqlnd
* php-xml
* php-zip

The installation wizard checks the PHP version and the presence of these modules before starting.

**Web server:** GRR 5 uses the Symfony framework for some of its pages. With Apache, the **`mod_rewrite`** module must be enabled and the `.htaccess` files must be taken into account (`AllowOverride All`). The rewrite rules are provided in the `.htaccess` file at the root of GRR.

**Other web server (Nginx…):** the `.htaccess` file is ignored. Reproduce its rules in the server configuration: the rewriting of pages to `public/index.php` and, above all, the **access restrictions** on internal files and on files attached to bookings (`personnalisation/docresa`).

:::warning
The `public/` folder must not be used as the document root of the site yet: install GRR in a folder of the web server, as for previous versions.
:::

## 2.2 - Client computer

A recent web browser that allows cookies and JavaScript.

# 3 - Installation

GRR can also be installed [with Docker](../installation-docker/index.md).

## 3.1 - Transferring the files

The first step is to transfer all the files from the downloaded archive to the web server.

To do this, use file transfer software (FTP) with the connection settings provided by your hosting provider or system administrator.

For example, you can create a "grr" directory in the web directory of the server ("htdocs" or "www" in the case of Apache).

Write permissions must be granted on:
* the `personnalisation` directory;
* the `temp` directory;
* the `var` directory (Symfony and translation cache).

:::warning
Until the installation is complete, the wizard is open to all visitors. Finish it before making the site accessible from outside.
:::

## 3.2 - Creating the database


You can choose between two types of installation for the MySQL database:
*  an automated installation, `Recommended`;
*  a manual installation, for experts only.


### 3.2.1 - Automated installation

Once the files are on the server, open a browser at the GRR address, for example http://www.mysite.com/grr, then follow the wizard. Its steps are:

1. **Language**: language of the wizard.
2. **Prerequisites**: check of the PHP version, PHP modules and write permissions.
3. **SQL server**: server address, MySQL login and password.
4. **Database**: choice of an existing database or creation of a new one, and table prefix.
5. **Your GRR**: name of the organisation, GRR language (other languages can be enabled in the [general settings](../../administration/parametrage-general/index.md)), time zone, email addresses, and creation of your administrator account (password of at least 8 characters).
6. **Creating the tables**, then **Finished**.

The wizard saves the connection settings in the `personnalisation/connect.inc.php` file. It also generates two keys in it that are specific to each installation:
* `$appSecret`: the application's secret key, required by the pages served by Symfony;
* `$gx_cleSecrete`: the encryption key for configuration passwords (SMTP server, LDAP directory).

:::warning
As soon as `connect.inc.php` is filled in, the wizard is no longer accessible, even if the database is down. To start an installation again, first delete this file from the server.
:::

:::warning
Keep the `connect.inc.php` file in your backups and do not change `$gx_cleSecrete`: without it, the encrypted passwords can no longer be read and must be entered again.
:::


### 3.2.2 - Manual installation

If you choose this installation, you must fill in the `connect.inc.php` file of the `personnalisation` folder yourself.

The `tables.my.sql` file (in the `installation` folder) contains all the MySQL tables as well as the minimum data GRR needs to work.

-  On the MySQL server:
   * create a database (with phpMyAdmin for example), such as "grr";
   * create a user for this database.
-  In a copy of the `tables.my.sql` file, replace the following variables (and the `grr_` table prefix if you use another one):

| Variable | Value |
| :--- | :--- |
| `VariableInstal01` | Name of the organisation |
| `VariableInstal02` | Address (URL) of GRR |
| `VariableInstal03` | Email address of the site manager |
| `VariableInstal04` | Email address of technical support |
| `VariableInstal05` | Password of the `ADMINISTRATEUR` account, **hashed** with the PHP function `password_hash()` |
| `VariableInstal06` | Email address of the `ADMINISTRATEUR` account |
| `VariableInstal07` | GRR version number |
| `VariableInstal08` | Default language (for example `en-gb`) |

-  Connect to the database and run this file.

Then add the two keys to `personnalisation/connect.inc.php`, with two **different** random values:

```php
$appSecret = "random_value_1";
$gx_cleSecrete = "random_value_2";
```

Each value can be generated with the command `php -r "echo bin2hex(random_bytes(32));"` (`$gx_cleSecrete` must be at least 32 characters long). An `APP_SECRET` environment variable defined on the server (for example `SetEnv APP_SECRET ...` in the Apache VirtualHost) takes precedence.


# 4 - After the installation

Once GRR is installed, log in with the administrator account created during the installation (login `ADMINISTRATEUR` for a manual installation).

Then start with:
* the [general settings](../../administration/parametrage-general/index.md);
* the configuration of [email sending](../../administration/notifications/serveurs-de-mails/index.md);
* the creation of your [areas and resources](../../administration/structure/index.md).

:::warning
It is recommended to delete the `installation` folder. It is supplied again with each version, for the database update.
:::

:::warning
Regularly check whether GRR updates are available and apply them for security reasons.
:::
