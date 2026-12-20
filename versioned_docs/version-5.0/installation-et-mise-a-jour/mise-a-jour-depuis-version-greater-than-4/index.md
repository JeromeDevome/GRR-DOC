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

:::warning Passage de la version 4 à la version 5
* PHP **8.3** minimum est requis.
* Le module Apache **`mod_rewrite`** doit être actif et les fichiers `.htaccess` pris en compte.
* Le répertoire `var` doit être accessible en écriture.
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


## 3.3 - Mise à jour de la base de données

En accédant à votre GRR avec un navigateur, l'installation ou la mise à jour vous est proposée. Sélectionnez `mise à jour` et vérifiez le résultat. Les erreurs non critiques peuvent être ignorées.

Si la proposition n'apparaît pas, accédez à l'adresse http://www.monsite.fr/grr/installation/maj.php _(à adapter)_.

La mise à jour est terminée.


## 3.4 - Après la mise à jour

* Pour des raisons de sécurité, supprimez le dossier `installation` du serveur.
* Le paramétrage a été réorganisé en version 5 : parcourez le nouveau menu d'administration, en particulier les pages de réglages de chaque thème (voir [Administration](../../administration/index.md)).
* Consultez le [tableau de bord](../../administration/tableau-de-bord/index.md) : le widget « Anomalies » signale les points à corriger (clé secrète absente, dossier d'installation présent…).
* Vérifiez l'[envoi des mails](../../administration/notifications/serveurs-de-mails/index.md) avec un mail de test.
* L'import des vacances scolaires françaises n'est plus intégré à GRR : il est proposé sous forme de [module](../../administration/systeme/modules/index.md).
