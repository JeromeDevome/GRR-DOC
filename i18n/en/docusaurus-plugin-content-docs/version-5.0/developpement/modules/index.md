---
title: "Modules"
sidebar_position: 2
---

An external module adds functions to GRR without modifying its files: it is kept during updates. Modules are installed in the `personnalisation/modules/` folder and managed from _(Administration => System => Modules)_.

Complete examples are available at https://github.com/JeromeDevome/GRR-Modules

:::note
A module written for GRR 4 must be checked before being used in 5.0: the configuration page is now called `admin_module_config` (instead of `admin_module`), and each POST form must contain the CSRF token (`SecuCsrf::Champ()`), otherwise it is rejected.
:::

## 1 - Structure of a module

A module is a folder whose name follows the rule **author + `__` + module name**, in alphanumeric characters without accents, spaces being replaced by `_`. Example: `devome__test_module`.

| File | Mandatory | Purpose |
| :------ | :---------- | :--- |
| `infos.php` | yes | Name, description, version and compatibility of the module |
| `installation.php` | yes | `Module` class: installation and update |
| `controleur.php` | no | Code run at the [hooks](../points-d-accroche/index.md) |
| `admin.php` | no | Configuration page of the module |

### infos.php

```
<?php
$module_nom = "Test module";
$module_description = "Used to test the import and activation of a module.";
$module_version = "1.1.0";
$module_versionBDD = 1; // To be incremented at each database change
$module_autheur = "JeromeB - DEVOME";
$module_copyright = "<a href='http://www.gnu.org/licenses/licenses.html'>GNU GPL</a>";

$module_repertoire = "devome__test_module"; // Folder name
$module_ref = "devome__test_module"; // Unique identifier, never changes during the life of the module

$module_version_grr_mini = "5.0.0";
$module_version_grr_max = "5.9.9";
?>
```

* `$module_ref` remains equal to the folder name of the first version, even if the folder is renamed later.
* `$module_version_grr_mini` and `$module_version_grr_max` indicate the compatible versions of GRR.
* `$module_administrable = false;` (optional): the module can be neither installed nor enabled from the interface. It is then enabled by the hosting provider in `personnalisation/configperso.inc.php` (see below).

#### Announcing module updates

GRR can tell administrators that a new version of the module is available. In `infos.php`, give the address of a JSON file, which must use `https`:

```php
$module_url_maj = "https://www.mysite.com/mymodule/maj.json";
```

```json
{
  "ref": "author__my_module",
  "versions": [
    {
      "version": "1.2.0",
      "date": "2026-12-30",
      "grr_mini": "5.0.0",
      "grr_max": "5.9.9",
      "url": "https://www.mysite.com/mymodule/1.2.0",
      "notes": "Display fix"
    }
  ]
}
```

* `ref` must be equal to `$module_ref`.
* `versions` and, for each version, `version` are mandatory; the other fields are optional. `url` must also use `https`.
* GRR selects the most recent version compatible with the installed version of GRR.
* Without `$module_url_maj`, GRR queries its official server, which only answers for the modules it knows.

### installation.php

The file declares a `Module` class with two static methods. `Installation()` must at least register the module in the `_modulesext` table, in the inactive state:

```
<?php
class Module{

	public static function Installation($nom, $versionBDD) {
		// Create the module's own tables here if necessary
		grr_sql_command("CREATE TABLE IF NOT EXISTS ".TABLE_PREFIX."_x_mymodule_data (
			id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
			room_id INT NOT NULL DEFAULT 0
		)");
		$sql = "INSERT INTO ".TABLE_PREFIX."_modulesext SET nom='".SecuChaine::ProtectDataSql($nom)."', actif ='0', version='".intval($versionBDD)."'";
		if (grr_sql_command($sql) < 0)
			fatal_error(1, "<p>" . grr_sql_error());
	}

	public static function MiseAJours() {
		// Update of the module's database according to $module_versionBDD
	}
}
?>
```

### Table naming

The tables created by a module have a reserved prefix, after `TABLE_PREFIX`:

| Prefix | Reserved for | Example |
| :------ | :-------- | :------ |
| `TABLE_PREFIX."_y_"` | DEVOME modules | `grr_y_codecles_code` |
| `TABLE_PREFIX."_x_"` | Modules created by third parties | `grr_x_mymodule_data` |

This way, neither a new version of GRR nor a DEVOME module will ever create a table with the same name as yours: your data cannot be overwritten.

This prefix is also used for the backup: the file created by GRR automatically contains the structure and data of all `_y_` and `_x_` tables, even if the module is disabled.

:::warning
If you write a module, always use the `_x_` prefix, followed by a name specific to your module. A table named otherwise **is not included in the GRR backup**: its data would be lost when restoring on another server.
:::

### controleur.php

This file is included at **each** hook for all active modules. The `$identifiant_hook` variable indicates the current hook, and the module adds its content to `$CtnHook[$identifiant_hook]`:

```
<?php
if (!function_exists('grr_sql_query'))
	exit; // prevents the file from being called directly

if($identifiant_hook == "hookHeader1"){
	$CtnHook['hookHeader1'] .= "Test Module!";
}
?>
```

The list of available hooks is on the [Hooks](../points-d-accroche/index.md) page.

### admin.php (configuration page)

If the module is active and contains an `admin.php` file, a "Configure" link appears in the list of modules. The page opens at the address `admin/admin.php?p=admin_module_config&m=<module_folder>` and is only accessible to general administrators.

The `admin.php` file is included by GRR, which then displays the result in the administration layout. It fills in:

| Variable | Purpose |
| :------- | :--- |
| `$trad['TitrePage']` | Page title |
| `$d['moduleContenu']` | HTML of the page (forms, tables...) |
| `$d['enregistrement']` | `1` = success, `3` = error |
| `$d['moduleMessage']` | Message displayed in case of success or error |

:::warning
The content of `$d['moduleContenu']` is displayed as is: escape each value yourself with `htmlspecialchars()`.
:::

:::warning
All POST requests of the administration are checked: add the CSRF token to each form on your page.
:::

```
$html .= "<form method='post' action='?p=admin_module_config&amp;m=devome__my_module'>".SecuCsrf::Champ();
```

## 2 - Installing a module

1. Download the module's ZIP file. The ZIP must contain the module folder at its root.
2. In _(Administration => System => Modules)_, import the ZIP file. It is extracted to `personnalisation/modules/`.
   _You can also copy the module folder directly to `personnalisation/modules/`._
3. Click **Install** (calls `Module::Installation()`), then **Activate**.

ZIP file import can be forbidden by adding to `personnalisation/configperso.inc.php`:

```
$gc_upload_Module = 0;
```

A module can also be enabled automatically, without going through the interface:

```
$gc_modulesActifs[] = "devome__my_module";
```

## 3 - Best practices

* Never modify GRR's core tables: create your own tables, named `TABLE_PREFIX."_x_<module>_..."` (see [Table naming](#table-naming)).
* Apply the rules of the [Coding standards](../codification/index.md) page: prepared statements, rights checks, output escaping.
* A module must not block GRR: catch your errors (`try { ... } catch (Throwable $e) { error_log(...); }`).
* Increment `$module_versionBDD` each time the structure of your tables changes, and handle the update in `MiseAJours()`.
