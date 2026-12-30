---
title: "Mise à jour - Depuis version < 4"
sidebar_position: 3
---

:::note
La mise à jour ne s'applique pas à l'offre MyGRR : l'ensemble de la prestation est compris dans l'offre.
:::


# 1 - Préambule

Cette page explique comment mettre à jour GRR depuis une version 1.X.X, 2.X.X ou 3.X.X vers la dernière version.
Si vous êtes déjà en version 4, suivez la procédure simplifiée [Mise à jour - Depuis version >= 4](../mise-a-jour-depuis-version-greater-than-4/index.md).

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

Vérifiez que votre serveur est compatible avec la dernière version de GRR : [2.1 Prérequis](../installation/index.md#21---serveur) (PHP 8.3 minimum, module Apache `mod_rewrite`).

# 3 - Mise à jour

## 3.1 - Récupération des fichiers personnalisés

:::note
Depuis la version GRR 1.7, tous les fichiers portant l'extension « .inc » ont été renommés avec l'extension « .inc.php ».
:::

Récupérez sur votre serveur les fichiers ci-dessous du dossier `include` :
* connect.inc.php
* config.inc.php
* config_ldap.inc.php (si vous avez configuré la connexion LDAP)

Ainsi que la totalité du dossier `images`.

:::warning
Depuis la version GRR 4.0, il est déconseillé de modifier le fichier `config.inc.php` : créez plutôt un fichier `configperso.inc.php` pour ne pas perdre vos modifications à chaque mise à jour.
:::

Si vous avez modifié le fichier `config.inc.php`, créez un fichier `configperso.inc.php` et reportez-y les paramètres propres à votre configuration, à partir de votre ancien fichier.
Selon l'ancienneté de votre version, beaucoup de paramètres de l'ancien `config.inc.php` sont devenus obsolètes, car ils sont maintenant réglables dans l'interface de GRR.

Les paramètres conservés ont changé de nom en version 5 : ils commencent tous par `$gc_`. Renommez-les comme indiqué à l'[étape 3.3 de la procédure depuis la version 4](../mise-a-jour-depuis-version-greater-than-4/index.md#33---variables-de-configpersoincphp-passage-en-version-5), sinon ils sont ignorés.

## 3.2 - Mise à jour des fichiers

Supprimez du serveur l'ensemble des fichiers de GRR. _(Supprimez plutôt qu'écraser, pour ne pas laisser des fichiers inutiles pouvant comporter des failles.)_
Transférez sur votre serveur les fichiers téléchargés à l'étape 2, sans oublier le fichier `.htaccess` à la racine.

Replacez les fichiers suivants dans le dossier `personnalisation` :
* connect.inc.php
* config_ldap.inc.php (si vous avez configuré la connexion LDAP)
* configperso.inc.php (si vous avez des modifications)

:::warning
Si votre fichier est antérieur à la version 1.9.7, il doit être renommé en « connect.inc.php » au lieu de « connect.inc ».
:::

Ajoutez ensuite la clé secrète de l'application dans `connect.inc.php`, comme indiqué à l'étape 3.2 de [la procédure depuis la version 4](../mise-a-jour-depuis-version-greater-than-4/index.md).

:::note
Les images devront être réimportées plus tard via l'administration.
:::


## 3.3 - Mise à jour de la base de données

Accédez à votre GRR avec un navigateur : vous êtes redirigé vers la page de mise à jour. Si ce n'est pas le cas, ouvrez l'adresse http://www.monsite.fr/grr/installation/maj.php _(à adapter)_.

Saisissez le **code de mise à jour**, lancez la mise à jour et vérifiez le résultat. Les erreurs non critiques peuvent être ignorées.

Le code est la valeur de `$gc_codeMaj` (`personnalisation/configperso.inc.php`) si elle est définie, sinon le mot de passe de la base de données : voir [Le code de mise à jour](../mise-a-jour-depuis-version-greater-than-4/index.md#le-code-de-mise-à-jour).

La mise à jour est terminée.

## 3.4 - Images

Réinsérez l'ensemble des images (logo, ressources…) via l'administration.

## 3.5 - Sécurité

Pour des raisons de sécurité, supprimez le dossier `installation` du serveur.
