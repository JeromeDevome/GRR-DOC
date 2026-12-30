---
title: "Installation"
sidebar_position: 1
---

:::note
L'installation ne s'applique pas à l'offre MyGRR : l'ensemble de l'installation est compris dans l'offre.
:::


# 1 - Téléchargement de GRR

Pour obtenir la dernière version de GRR, téléchargez l'archive sur GitHub : [https://github.com/JeromeDevome/GRR/releases](https://github.com/JeromeDevome/GRR/releases)

:::warning
Il est déconseillé d'utiliser les versions « Pre-release » sur un serveur en production. N'utilisez pas non plus directement le code des branches GitHub : il peut contenir des développements en cours de test.
:::


# 2 - Prérequis

## 2.1 - Serveur

GRR fonctionne sur un serveur web avec PHP et MySQL. Nous ne détaillerons pas leur installation, qui varie selon le serveur. Prévoyez au moins 200 Mo d'espace disque pour le code de GRR. Le processeur et la mémoire dépendent du nombre d'utilisateurs.


| Version de GRR       | Service | Mini & Max       |
| :------------------- | :-----: | ---------------: |
| `>= 4.0 et <= 4.2`   | PHP     | 7.2.5 à 8.1.X    |
|                      | SQL     | 5.4 à 5.7        |
| `>= 4.3 et <= 4.4`   | PHP     | 7.2.5 à 8.3.2    |
|                      | SQL     | 5.4 à 8.4        |
| `>= 4.5 et <= 4.6`   | PHP     | 8.1.0 à 8.3      |
|                      | SQL     | 5.4 à 8.4        |
| `>= 5.0`             | PHP     | 8.3.0 à 8.6      |
|                      | SQL     | 5.4 à 9.6        |

**Les modules PHP suivants sont obligatoires pour le bon fonctionnement de GRR :**
* php-dom (souvent fourni avec php-xml)
* php-fileinfo
* php-gd
* php-intl
* php-mbstring
* php-mysqli
* php-mysqlnd
* php-xml
* php-zip

L'assistant d'installation vérifie la version de PHP et la présence de ces modules avant de commencer.

**Serveur web :** GRR 5 utilise le framework Symfony pour une partie de ses pages. Avec Apache, le module **`mod_rewrite`** doit être activé et les fichiers `.htaccess` doivent être pris en compte (`AllowOverride All`). Les règles de réécriture sont fournies dans le fichier `.htaccess` à la racine de GRR.

:::warning
Le dossier `public/` ne doit pas encore être utilisé comme racine (document root) du site : installez GRR dans un dossier du serveur web, comme pour les versions précédentes.
:::

## 2.2 - Poste client

Un navigateur web récent autorisant les cookies et JavaScript.

**Autre serveur web (Nginx…) :** le fichier `.htaccess` est ignoré. Reproduisez ses règles dans la configuration du serveur : la réécriture des pages vers `public/index.php`, et surtout les **interdictions d'accès** aux fichiers internes et aux fichiers joints aux réservations (`personnalisation/docresa`).

# 3 - Installation

GRR peut aussi être installé [avec Docker](../installation-docker/index.md).

## 3.1 - Transfert des fichiers

La première étape consiste à transférer tous les fichiers de l'archive téléchargée vers le serveur web.

Pour cela, utilisez un logiciel de transfert de fichiers (FTP) avec les paramètres de connexion fournis par votre hébergeur ou par l'administrateur système.

Vous pouvez par exemple créer un répertoire « grr » dans le répertoire web du serveur (« htdocs » ou « www » dans le cas d'Apache).

Les droits d'écriture doivent être attribués :
* au répertoire `personnalisation` ;
* au répertoire `temp` ;
* au répertoire `var` (cache de Symfony et des traductions).

:::warning
Tant que l'installation n'est pas terminée, l'assistant est ouvert à tous les visiteurs. Terminez-la avant de rendre le site accessible de l'extérieur.
:::

## 3.2 - Création de la base


Vous avez le choix entre deux types d'installation de la base de données MySQL :
*  une installation automatisée, `Recommandé` ;
*  une installation manuelle, réservée aux experts.


### 3.2.1 - Installation automatisée

Une fois les fichiers en place sur le serveur, ouvrez un navigateur à l'adresse de GRR, par exemple http://www.monsite.fr/grr, puis suivez l'assistant. Ses étapes sont :

1. **Langue** : langue de l'assistant.
2. **Prérequis** : contrôle de la version de PHP, des modules PHP et des droits d'écriture.
3. **Serveur SQL** : adresse du serveur, identifiant et mot de passe MySQL.
4. **Base de données** : choix d'une base existante ou création d'une nouvelle base, et préfixe des tables.
5. **Votre GRR** : nom de l'établissement, langue de GRR (d'autres langues pourront être activées dans le [paramétrage général](../../administration/parametrage-general/index.md)), fuseau horaire, adresses mail, et création de votre compte administrateur (mot de passe d'au moins 8 caractères).
6. **Création des tables**, puis **Terminé**.

L'assistant enregistre les paramètres de connexion dans le fichier `personnalisation/connect.inc.php`. Il y génère aussi deux clés propres à chaque installation :
* `$appSecret` : la clé secrète de l'application, nécessaire aux pages servies par Symfony ;
* `$gx_cleSecrete` : la clé de chiffrement des mots de passe de configuration (serveur SMTP, annuaire LDAP).

:::warning
Dès que `connect.inc.php` est renseigné, l'assistant n'est plus accessible, même si la base de données est en panne. Pour recommencer une installation, supprimez d'abord ce fichier du serveur.
:::

:::warning
Conservez le fichier `connect.inc.php` dans vos sauvegardes et ne modifiez pas `$gx_cleSecrete` : sans elle, les mots de passe chiffrés ne peuvent plus être relus et doivent être ressaisis.
:::


### 3.2.2 - Installation manuelle

Si vous optez pour cette installation, vous devez renseigner vous-même le fichier `connect.inc.php` du dossier `personnalisation`.

Le fichier `tables.my.sql` (dans le dossier `installation`) contient l'ensemble des tables MySQL ainsi que les données minimales pour que GRR fonctionne.

-  Sur le serveur MySQL :
   * créez une base (avec phpMyAdmin par exemple), par exemple « grr » ;
   * créez un utilisateur de cette base.
-  Dans une copie du fichier `tables.my.sql`, remplacez les variables suivantes (et le préfixe `grr_` des tables si vous en utilisez un autre) :

| Variable | Valeur |
| :--- | :--- |
| `VariableInstal01` | Nom de l'établissement |
| `VariableInstal02` | Adresse (URL) de GRR |
| `VariableInstal03` | Adresse mail du gestionnaire du site |
| `VariableInstal04` | Adresse mail du support technique |
| `VariableInstal05` | Mot de passe du compte `ADMINISTRATEUR`, **haché** avec la fonction PHP `password_hash()` |
| `VariableInstal06` | Adresse mail du compte `ADMINISTRATEUR` |
| `VariableInstal07` | Numéro de version de GRR |
| `VariableInstal08` | Langue par défaut (par exemple `fr-fr`) |

-  Connectez-vous à la base et exécutez ce fichier.

Ajoutez ensuite les deux clés dans `personnalisation/connect.inc.php`, avec deux valeurs aléatoires **différentes** :

```php
$appSecret = "valeur_aléatoire_1";
$gx_cleSecrete = "valeur_aléatoire_2";
```

Chaque valeur peut être générée avec la commande `php -r "echo bin2hex(random_bytes(32));"` (`$gx_cleSecrete` doit faire au moins 32 caractères). Une variable d'environnement `APP_SECRET` définie sur le serveur (par exemple `SetEnv APP_SECRET ...` dans le VirtualHost Apache) reste prioritaire.


# 4 - L'après

Une fois GRR installé, connectez-vous avec le compte administrateur créé pendant l'installation (identifiant `ADMINISTRATEUR` en installation manuelle).

Commencez ensuite par :
* le [paramétrage général](../../administration/parametrage-general/index.md) ;
* la configuration de l'[envoi des mails](../../administration/notifications/serveurs-de-mails/index.md) ;
* la création de vos [domaines et ressources](../../administration/structure/index.md).

:::warning
Il est conseillé de supprimer le dossier `installation`. Il est fourni de nouveau avec chaque version, pour la mise à jour de la base.
:::

:::warning
Vérifiez régulièrement si des mises à jour de GRR sont disponibles et appliquez-les pour des raisons de sécurité.
:::
