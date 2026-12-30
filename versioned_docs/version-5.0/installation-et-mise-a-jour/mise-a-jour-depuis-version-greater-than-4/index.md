---
title: "Mise à jour - Depuis version >= 4"
sidebar_position: 2
---

:::note
La mise à jour ne s'applique pas à l'offre MyGRR : l'ensemble de la prestation est compris dans l'offre.
:::


# 1 - Préambule

Cette page explique comment mettre à jour GRR depuis une version 4.X.X vers la dernière version.
Si vous êtes sur une version plus ancienne, suivez la procédure [Mise à jour - Depuis version < 4](../mise-a-jour-depuis-version-less-than-4/index.md).

Il est fortement conseillé de mettre à jour GRR régulièrement. Les mises à jour peuvent comporter des nouveautés, des corrections, des correctifs de sécurité, et malheureusement des bogues.

Vous pouvez faire des sauts de versions : il n'est pas nécessaire d'installer les versions intermédiaires. Une fois la base de données mise à jour, il est déconseillé de revenir à une version antérieure.

Dans tous les cas, ni les développeurs, ni DEVOME ne sont responsables des dysfonctionnements et des dommages que cela peut occasionner.

:::warning
Avant de commencer, faites une sauvegarde complète de vos fichiers et de la base SQL.
:::


# 2 - Prérequis

Téléchargez la dernière version de GRR sur GitHub : [https://github.com/JeromeDevome/GRR/releases](https://github.com/JeromeDevome/GRR/releases)

:::warning
Il est déconseillé d'utiliser les versions « Pre-release » sur un serveur en production.
:::

Vérifiez que votre serveur est compatible avec la dernière version de GRR : [2.1 Prérequis](../installation/index.md#21---serveur).

:::warning[Passage de la version 4 à la version 5]
* PHP **8.3** minimum est requis.
* Le module Apache **`mod_rewrite`** doit être actif et les fichiers `.htaccess` pris en compte.
* Le répertoire `var` doit être accessible en écriture.
* Les variables de `personnalisation/configperso.inc.php` ont changé de nom : elles [doivent être renommées](#33---variables-de-configpersoincphp-passage-en-version-5).
* La mise à jour de la base demande un [code](#le-code-de-mise-à-jour).
* L'authentification SSO par **Lasso** (SAML / Liberty) est supprimée : les installations concernées repassent à l'authentification locale. Avant la mise à jour, assurez-vous de disposer d'un compte administrateur local, puis utilisez l'[authentification HTTP](../../administration/authentification/configuration-sso/index.md).
* Les modules écrits pour GRR 4 doivent être vérifiés : leurs formulaires doivent envoyer le jeton CSRF, sinon ils sont refusés (voir [Développement > Modules](../../developpement/modules/index.md)).
:::

**Désactivez les modules externes avant la mise à jour**, dans l'administration de votre version actuelle (_Configuration générale > Modules_), et notez lesquels étaient actifs. Un module incompatible avec la nouvelle version peut bloquer toutes les pages de GRR, y compris la connexion. Les données des modules sont conservées.

Retirez aussi temporairement ceux qui sont activés dans `personnalisation/configperso.inc.php` (`$modulesActifs`).

:::note
Si un module ajoute un contrôle à la connexion, comme une double authentification, ce contrôle ne s'applique plus tant que le module est désactivé.
:::

# 3 - Mise à jour

## 3.1 - Mise à jour des fichiers

Supprimez du serveur l'ensemble des fichiers de GRR **à l'exception du dossier « personnalisation »**. _(Supprimez plutôt qu'écraser, pour ne pas laisser des fichiers inutiles pouvant comporter des failles.)_

Transférez ensuite sur votre serveur les fichiers téléchargés à l'étape 2, sans oublier le fichier `.htaccess` à la racine.


## 3.2 - Clés secrètes (passage en version 5)

GRR 5 utilise deux clés propres à chaque installation. Une nouvelle installation les crée automatiquement, mais pas une mise à jour depuis la version 4 : ajoutez les lignes suivantes dans `personnalisation/connect.inc.php`, avec deux valeurs aléatoires **différentes** :

```php
$appSecret = "valeur_aléatoire_1";
$gx_cleSecrete = "valeur_aléatoire_2";
```

* `$appSecret` est la clé secrète de l'application, nécessaire aux pages servies par Symfony. Vous pouvez aussi définir la variable d'environnement `APP_SECRET` sur le serveur (par exemple `SetEnv APP_SECRET ...` dans le VirtualHost Apache), qui reste prioritaire.
* `$gx_cleSecrete` (32 caractères minimum) chiffre les mots de passe de configuration (serveur SMTP, annuaire LDAP). Sans elle, ces mots de passe restent enregistrés en clair et le [tableau de bord](../../administration/tableau-de-bord/index.md) le signale.

Générez chaque valeur avec la commande `php -r "echo bin2hex(random_bytes(32));"` (64 caractères hexadécimaux).

:::warning
Ne réutilisez pas la valeur d'une autre installation ni une valeur d'exemple. Une fois les mots de passe chiffrés, ne modifiez plus `$gx_cleSecrete` : ils ne pourraient plus être relus et devraient être ressaisis.
:::


## 3.3 - Variables de configperso.inc.php (passage en version 5)

Si vous n'avez pas de fichier `personnalisation/configperso.inc.php`, passez à l'étape suivante.

En version 5, les options de configuration commencent par `$gc_`. Les anciens noms ne sont plus reconnus : renommez chaque variable de votre fichier.

:::warning
GRR n'affiche **aucun message** pour une variable restée à l'ancien nom : votre réglage est ignoré et la valeur par défaut s'applique. Vérifiez en particulier les options de sécurité, comme `$forcer_MAJ` ou `$upload_Module`.
:::

| Ancien nom | Règle | Exemples |
| :--- | :--- | :--- |
| Commence par `$gc` sans tiret bas | `$gc` devient `$gc_` | `$gcDossierImg` → `$gc_DossierImg`<br/>`$gcTailleMaxDocResa` → `$gc_TailleMaxDocResa` |
| Commence par `$g` suivi d'une majuscule | `$g` devient `$gc_` | `$gRecherche_MAJ` → `$gc_Recherche_MAJ`<br/>`$gWarningBackup` → `$gc_WarningBackup`<br/>`$gMaxMail` → `$gc_MaxMail` |
| Autres noms | Ajouter `gc_` après le `$` | `$forcer_MAJ` → `$gc_forcer_MAJ`<br/>`$upload_Module` → `$gc_upload_Module`<br/>`$modulesActifs` → `$gc_modulesActifs`<br/>`$sso_restrictions` → `$gc_sso_restrictions`<br/>`$menuAdminComplNiv1` → `$gc_menuAdminComplNiv1` |

Respectez les majuscules et les minuscules. La liste complète des options se trouve dans `include/config.inc.php`, à consulter sans le modifier.

* L'option `$motDePasseConfig` n'existe plus : supprimez-la.
* Exception : `$correct_diff_time_local_serveur` garde son nom.
* Ne renommez pas les variables de `connect.inc.php` (`$dbHost`, `$dbUser`, `$table_prefix`…).
* Les modules et les développements personnels qui utilisent les anciens noms doivent aussi être adaptés : voir [les préfixes des variables globales](../../developpement/codification/index.md#préfixes-des-variables-globales).


## 3.4 - Mise à jour de la base de données

Accédez à votre GRR avec un navigateur : vous êtes redirigé vers la page de mise à jour. Si ce n'est pas le cas, ouvrez l'adresse http://www.monsite.fr/grr/installation/maj.php _(à adapter)_.

Saisissez le **code de mise à jour**, lancez la mise à jour et vérifiez le résultat. Les erreurs non critiques peuvent être ignorées.

La mise à jour est terminée.

### Le code de mise à jour

Nouveauté GRR 5 : la mise à jour de la base demande un code, pour qu'un visiteur ne puisse pas la lancer à votre place.

| Situation | Code à saisir |
| :--- | :--- |
| `$gc_codeMaj` est défini dans `personnalisation/configperso.inc.php` | Cette valeur |
| `$gc_codeMaj` n'est pas défini | Le mot de passe de la base de données (`$dbPass` dans `personnalisation/connect.inc.php`) |
| Aucun des deux n'est défini | Aucun, mais la mise à jour n'est possible que depuis le serveur lui-même (`localhost`) |

Pour choisir votre propre code, ajoutez cette ligne dans `personnalisation/configperso.inc.php` (créez le fichier s'il n'existe pas, en commençant par `<?php`) :

```php
$gc_codeMaj = "votre code";
```

:::tip
Sans HTTPS, le code circule en clair sur le réseau. Un code dédié évite d'exposer le mot de passe de la base.
:::

:::warning
Si GRR est derrière un proxy installé sur le même serveur et que le mot de passe de la base est vide, définissez `$gc_codeMaj` : tous les visiteurs pourraient sinon être considérés comme locaux.
:::

### Forcer une mise à jour

Si une mise à jour s'est mal passée, elle peut être rejouée depuis une version plus ancienne, avec le lien « Forcer MaJ » de la page `maj.php` ou à l'adresse `installation/maj.php?forcemaj=<version de la base>`. Le code est alors **toujours** obligatoire, même depuis `localhost`.

:::warning
Certaines étapes recréent des tables et peuvent effacer des données : faites une sauvegarde avant de forcer une mise à jour.
:::

Pour interdire cette possibilité, ajoutez `$gc_forcer_MAJ = 0;` dans `personnalisation/configperso.inc.php`.


## 3.5 - Après la mise à jour

* Pour des raisons de sécurité, supprimez le dossier `installation` du serveur.
* Le paramétrage a été réorganisé en version 5 : parcourez le nouveau menu d'administration, en particulier les pages de réglages de chaque thème (voir [Administration](../../administration/index.md)).
* Consultez le [tableau de bord](../../administration/tableau-de-bord/index.md) : le widget « Anomalies » signale les points à corriger (clé secrète absente, dossier d'installation présent…).
* Vérifiez l'[envoi des mails](../../administration/notifications/serveurs-de-mails/index.md) avec un mail de test.
* Les fichiers joints aux réservations ne s'ouvrent plus par leur adresse directe : les anciens liens copiés dans un mail ou un document ne fonctionnent plus. Le téléchargement se fait depuis la fiche de la réservation.
* Mettez à jour vos [modules](../../administration/systeme/modules/index.md), puis réactivez-les **un par un** en vérifiant que GRR fonctionne après chacun. Si un module bloque GRR, renommez son dossier dans `personnalisation/modules` : il ne sera plus chargé.
* L'import des vacances scolaires françaises n'est plus intégré à GRR : il est proposé sous forme de [module](../../administration/systeme/modules/index.md).
