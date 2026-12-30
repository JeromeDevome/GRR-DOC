---
title: "Modules"
sidebar_position: 2
---

Un module externe ajoute des fonctions à GRR sans modifier ses fichiers : il est conservé lors des mises à jour. Les modules sont installés dans le dossier `personnalisation/modules/` et gérés depuis _(Administration => Système => Modules)_.

Des exemples complets sont disponibles sur https://github.com/JeromeDevome/GRR-Modules

:::note
Un module écrit pour GRR 4 doit être vérifié avant d'être utilisé en 5.0 : la page de configuration se nomme désormais `admin_module_config` (au lieu de `admin_module`), et chaque formulaire POST doit contenir le jeton CSRF (`SecuCsrf::Champ()`), sinon il est refusé.
:::

## 1 - Structure d'un module

Un module est un dossier dont le nom suit la règle **auteur + `__` + nom du module**, en caractères alphanumériques sans accent, les espaces étant remplacés par `_`. Exemple : `devome__test_module`.

| Fichier | Obligatoire | Rôle |
| :------ | :---------- | :--- |
| `infos.php` | oui | Nom, description, version et compatibilité du module |
| `installation.php` | oui | Classe `Module` : installation et mise à jour |
| `controleur.php` | non | Code exécuté aux [points d'accroche](../points-d-accroche/index.md) |
| `admin.php` | non | Page de configuration du module |

### infos.php

```
<?php
$module_nom = "Test module";
$module_description = "Permet de tester l'import et l'activation de module.";
$module_version = "1.1.0";
$module_versionBDD = 1; // À incrémenter à chaque modification de la base
$module_autheur = "JeromeB - DEVOME";
$module_copyright = "<a href='http://www.gnu.org/licenses/licenses.html'>GNU GPL</a>";

$module_repertoire = "devome__test_module"; // Nom du dossier
$module_ref = "devome__test_module"; // Identifiant unique, ne change jamais pendant la vie du module

$module_version_grr_mini = "5.0.0";
$module_version_grr_max = "5.9.9";
?>
```

* `$module_ref` reste égal au nom du dossier de la première version, même si le dossier est renommé ensuite.
* `$module_version_grr_mini` et `$module_version_grr_max` indiquent les versions de GRR compatibles.
* `$module_administrable = false;` (facultatif) : le module ne peut pas être installé ni activé depuis l'interface. Il est alors activé par l'hébergeur dans `personnalisation/configperso.inc.php` (voir plus bas).

#### Annoncer les mises à jour du module

GRR peut signaler aux administrateurs qu'une nouvelle version du module est disponible. Indiquez dans `infos.php` l'adresse, obligatoirement en `https`, d'un fichier JSON :

```php
$module_url_maj = "https://www.monsite.fr/monmodule/maj.json";
```

```json
{
  "ref": "auteur__mon_module",
  "versions": [
    {
      "version": "1.2.0",
      "date": "2026-12-30",
      "grr_mini": "5.0.0",
      "grr_max": "5.9.9",
      "url": "https://www.monsite.fr/monmodule/1.2.0",
      "notes": "Correction de l'affichage"
    }
  ]
}
```

* `ref` doit être égal à `$module_ref`.
* `versions` et, pour chaque version, `version` sont obligatoires ; les autres champs sont facultatifs. `url` doit aussi être en `https`.
* GRR retient la version la plus récente compatible avec la version de GRR installée.
* Sans `$module_url_maj`, GRR interroge son serveur officiel, qui ne répond que pour les modules qu'il connaît.

### installation.php

Le fichier déclare une classe `Module` avec deux méthodes statiques. `Installation()` doit au minimum enregistrer le module dans la table `_modulesext`, à l'état inactif :

```
<?php
class Module{

	public static function Installation($nom, $versionBDD) {
		// Créez ici les tables propres au module si nécessaire
		grr_sql_command("CREATE TABLE IF NOT EXISTS ".TABLE_PREFIX."_x_monmodule_donnees (
			id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
			room_id INT NOT NULL DEFAULT 0
		)");
		$sql = "INSERT INTO ".TABLE_PREFIX."_modulesext SET nom='".SecuChaine::ProtectDataSql($nom)."', actif ='0', version='".intval($versionBDD)."'";
		if (grr_sql_command($sql) < 0)
			fatal_error(1, "<p>" . grr_sql_error());
	}

	public static function MiseAJours() {
		// Mise à jour de la base du module selon $module_versionBDD
	}
}
?>
```

### Nommage des tables

Les tables créées par un module portent un préfixe réservé, après `TABLE_PREFIX` :

| Préfixe | Réservé à | Exemple |
| :------ | :-------- | :------ |
| `TABLE_PREFIX."_y_"` | Modules DEVOME | `grr_y_codecles_code` |
| `TABLE_PREFIX."_x_"` | Modules créés par des tiers | `grr_x_monmodule_donnees` |

Ainsi, ni une nouvelle version de GRR ni un module DEVOME ne créera jamais une table portant le même nom que les vôtres : vos données ne peuvent pas être écrasées.

Ce préfixe sert aussi à la sauvegarde : le fichier créé par GRR contient automatiquement la structure et les données de toutes les tables en `_y_` et `_x_`, même si le module est désactivé.

:::warning
Si vous écrivez un module, utilisez toujours le préfixe `_x_`, suivi d'un nom propre à votre module. Une table nommée autrement **n'est pas incluse dans la sauvegarde** de GRR : ses données seraient perdues lors d'une restauration sur un autre serveur.
:::

### controleur.php

Ce fichier est inclus à **chaque** point d'accroche pour tous les modules actifs. La variable `$identifiant_hook` indique l'accroche en cours, et le module ajoute son contenu dans `$CtnHook[$identifiant_hook]` :

```
<?php
if (!function_exists('grr_sql_query'))
	exit; // empêche l'appel direct du fichier

if($identifiant_hook == "hookHeader1"){
	$CtnHook['hookHeader1'] .= "Test Module !";
}
?>
```

La liste des accroches disponibles est sur la page [Points d'accroche](../points-d-accroche/index.md).

### admin.php (page de configuration)

Si le module est actif et contient un fichier `admin.php`, un lien « Configurer » apparaît dans la liste des modules. La page s'ouvre à l'adresse `admin/admin.php?p=admin_module_config&m=<dossier_du_module>` et n'est accessible qu'aux administrateurs généraux.

Le fichier `admin.php` est inclus par GRR, qui affiche ensuite le résultat dans la mise en page de l'administration. Il remplit :

| Variable | Rôle |
| :------- | :--- |
| `$trad['TitrePage']` | Titre de la page |
| `$d['moduleContenu']` | HTML de la page (formulaires, tableaux...) |
| `$d['enregistrement']` | `1` = succès, `3` = erreur |
| `$d['moduleMessage']` | Message affiché en cas de succès ou d'erreur |

:::warning
Le contenu de `$d['moduleContenu']` est affiché tel quel : échappez vous-même chaque valeur avec `htmlspecialchars()`.
:::

:::warning
Toutes les requêtes POST de l'administration sont contrôlées : ajoutez le jeton CSRF dans chaque formulaire de votre page.
:::

```
$html .= "<form method='post' action='?p=admin_module_config&amp;m=devome__mon_module'>".SecuCsrf::Champ();
```

## 2 - Installer un module

1. Téléchargez le fichier ZIP du module. Le ZIP doit contenir le dossier du module à sa racine.
2. Dans _(Administration => Système => Modules)_, importez le fichier ZIP. Il est décompressé dans `personnalisation/modules/`.
   _Vous pouvez aussi copier directement le dossier du module dans `personnalisation/modules/`._
3. Cliquez sur **Installer** (appelle `Module::Installation()`), puis sur **Activer**.

L'import de fichiers ZIP peut être interdit en ajoutant dans `personnalisation/configperso.inc.php` :

```
$gc_upload_Module = 0;
```

Un module peut aussi être activé d'office, sans passer par l'interface :

```
$gc_modulesActifs[] = "devome__mon_module";
```

## 3 - Bonnes pratiques

* Ne modifiez jamais les tables du cœur de GRR : créez vos propres tables, nommées `TABLE_PREFIX."_x_<module>_..."` (voir [Nommage des tables](#nommage-des-tables)).
* Appliquez les règles de la page [Codification](../codification/index.md) : requêtes préparées, contrôle des droits, échappement de l'affichage.
* Un module ne doit pas bloquer GRR : interceptez vos erreurs (`try { ... } catch (Throwable $e) { error_log(...); }`).
* Incrémentez `$module_versionBDD` à chaque changement de structure de vos tables, et gérez la mise à jour dans `MiseAJours()`.
