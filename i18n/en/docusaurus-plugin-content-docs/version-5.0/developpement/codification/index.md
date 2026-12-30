---
title: "Coding standards"
sidebar_position: 1
---

:::note
**GRR 5.0** is based on the **Symfony 7.4** framework and requires PHP 8.3 minimum. Some of the pages have already been rewritten as Symfony controllers; the rest of the code (administration, common functions) still follows the organisation of GRR 4.
:::

## 1 - File organisation

| Folder / file | Content |
| :---------------- | :------ |
| `app.php` | Entry point of the public pages and the account, routed by Symfony |
| `src/Devome/Grr/` | Symfony code (`Devome\Grr` namespace): `Controller/`, `Api/`, `Service/`, `Twig/`, `Securite/`, `Routing/`... |
| `config/` | Symfony configuration: `routes.yaml`, `services.yaml`, `packages/` |
| `templates/` | Twig templates of the public pages and the account (`reservation/`, `account/`, `symfony/`) |
| `admin/` | Administration: `controleurs/` (PHP), `templates/` (Twig), `admin/admin.php?p=<page>` |
| `include/` | Common functions and classes: database, security, settings, emails, hooks |
| `translations/` | YAML translation catalogues (`messages.fr-fr.yaml`, `messages.en-gb.yaml`...) |
| `themes/` | Graphic themes |
| `personnalisation/` | Files specific to each installation: database connection, `APP_SECRET` key, configuration, modules |
| `tests/` | Smoke tests (`symfony_smoke.php`, `api_smoke.php`) |
| `bin/console` | Symfony console |

The `compte/` and `reservation/` folders of GRR 4 have been removed.

:::warning
Do not modify GRR's core files for a particular installation: your changes would be lost at the next update. Use the `personnalisation/` folder and [modules](../modules/index.md).
:::

## 2 - Writing rules

* **File header:** each PHP file in `include/` and `admin/` starts with a comment block giving its name, its purpose, the date it was last modified, the author and the GPL licence.
* **Symfony code:** classes in `src/Devome/Grr/`, loaded automatically (PSR-4). Routes are declared with attributes in the controllers.
* **Language:** the code, comments and variable names are mostly in French.
* **Displayed texts:** never hard-coded. Add the key to `translations/messages.fr-fr.yaml` (and the other languages). This catalogue is the single source: it is used by Symfony (`'my_key'|trans` in Twig) and by `get_vocab("my_key")` in the historical GRR code.
* **Settings:** read an application setting with `Settings::get("setting_name")`.
* **Tables:** always prefix table names with the `TABLE_PREFIX` constant (`TABLE_PREFIX."_entry"`).

### Global variable prefixes

GRR's global variables are grouped into families, recognisable by their prefix:

| Prefix | Family | Defined in | Examples |
| :------ | :------ | :---------- | :------- |
| `$gc_` | **Configuration**: technical options of the installation | `include/config.inc.php` | `$gc_upload_Module`, `$gc_modulesActifs`, `$gc_csrf_mode`, `$gc_codeMaj`, `$gc_TailleMaxDocResa` |
| `$gm_` | **GRR information**: version, database version, PHP / MySQL prerequisites, list of tables | `include/misc.inc.php` | `$gm_version_grr`, `$gm_version_bdd`, `$gm_php_mini`, `$gm_liste_tables` |
| `$gx_` | **Secret keys** specific to the installation | `personnalisation/connect.inc.php` | `$gx_cleSecrete` (encryption of the passwords saved in the configuration: SMTP, LDAP...) |

* **`$gc_`**: do not modify `include/config.inc.php`, it is replaced at each update. To change a value, redefine the variable in `personnalisation/configperso.inc.php`: this file is loaded at the end of `config.inc.php` and its values replace the default ones.
* **`$gm_`**: values set by each version of GRR, read-only. Never redefine them.
* **`$gx_`**: never leave the server and are never saved in the database. Do not change `$gx_cleSecrete` after saving a password in the configuration: it could no longer be decrypted.

A new global variable must use the prefix of its family.

## 3 - Database

Database access goes through the functions of `include/mysql.inc.php`:

| Function | Purpose |
| :------- | :--- |
| `grr_sql_query($sql, $types, $params)` | Read query, returns a result |
| `grr_sql_query1($sql, $types, $params)` | Returns the first value of the first row |
| `grr_sql_command($sql, $types, $params)` | Write query, returns the number of rows modified (-1 on error) |
| `grr_sql_in($values, $type)` | Prepares an `IN (?, ?, ...)` clause for a list of values |
| `grr_sql_row($res, $i)` / `grr_sql_count($res)` | Reads a row / number of rows |

Use **prepared statements** whenever a value comes from outside (form, URL, cookie, imported file, API). The types follow the mysqli syntax (`i` integer, `s` string, `d` decimal):

```
$sql = "SELECT nom FROM ".TABLE_PREFIX."_utilisateurs WHERE login = ? AND etat = ?";
$res = grr_sql_query($sql, "ss", [$login, 'actif']);
```

## 4 - Security

* **Data received:** retrieve variables with `SecuChaine::GetFormVarSecure($name, 'int')` or `SecuChaine::GetFormVarSecure($name, 'string')`. The `string` type encodes the text with `htmlspecialchars()` (`SecuChaine::CleanInput()`): the database therefore contains text that is already encoded. To display a value again in a form field, use `SecuChaine::DecodeInput()`.
* **Forms:** forms are sent by POST and protected by a CSRF token. In a Twig template, add `{{ csrf_champ() }}` to the form (or `csrf_jeton()` for an AJAX call).
* **Actions through a link (GET):** the link carries the token (`?csrf_jeton=...`). The check is triggered by the first write to the database: if the action modifies or deletes a **file** before that, first call `SecuCsrf::ControlerEcriture('UPDATE '.TABLE_PREFIX.'_setting');`, otherwise the file would be modified even without a valid token.
* **Rights:** at the top of an administration controller, check the user's level with `SecuAccess::CheckAccess($level, $back)` (6 = general administrator). Other functions of the `SecuAccess` class check the rights on an area or a resource (`UserArea`, `UserResource`, `IsAllowedToModifyResa`...).
* **Display:** Twig automatically escapes what it displays.
  * No `|raw` by default. To keep line breaks: `{{ text|nl2br }}`.
  * For HTML entered on purpose (editor, welcome message, T&C...), use the `|html_sur` cleaning filter rather than `|raw`.
  * In a `<script>` block: `{{ value|json_encode|raw }}`, **without quotes around it**.
  * In HTML built in PHP, pass each value through `htmlspecialchars()`.
* **File paths:** never include a file whose name comes from the user without filtering it and comparing it with a list of allowed values.

The full guide is in the repository (in French): `docs/securite-affichage-twig.md`.

## 5 - Tests

Before proposing a change, run the tests from the root of GRR:

```
composer test
```

They are also run automatically by GitHub Actions on each _pull request_.

## 6 - Contributing

1. Create a branch from `master` (or from `GRR-4.6.X` for a 4.6 fix).
2. Make your changes following the rules above and check that the tests pass.
3. Submit a _pull request_ on https://github.com/JeromeDevome/GRR describing the problem fixed or the feature added.

For a bug or an idea without code, open an _issue_ with the bug report or feature request template.
