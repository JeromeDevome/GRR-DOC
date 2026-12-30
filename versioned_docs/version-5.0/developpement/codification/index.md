---
title: "Codification"
sidebar_position: 1
---

:::note
**GRR 5.0** repose sur le framework **Symfony 7.4** et demande PHP 8.3 minimum. Une partie des pages est déjà réécrite en contrôleurs Symfony, le reste du code (administration, fonctions communes) suit encore l'organisation de GRR 4.
:::

## 1 - Organisation des fichiers

| Dossier / fichier | Contenu |
| :---------------- | :------ |
| `app.php` | Point d'entrée des pages publiques et du compte, routé par Symfony |
| `src/Devome/Grr/` | Code Symfony (espace de noms `Devome\Grr`) : `Controller/`, `Api/`, `Service/`, `Twig/`, `Securite/`, `Routing/`... |
| `config/` | Configuration Symfony : `routes.yaml`, `services.yaml`, `packages/` |
| `templates/` | Gabarits Twig des pages publiques et du compte (`reservation/`, `account/`, `symfony/`) |
| `admin/` | Administration : `controleurs/` (PHP), `templates/` (Twig), `admin/admin.php?p=<page>` |
| `include/` | Fonctions et classes communes : base de données, sécurité, réglages, mails, hooks |
| `translations/` | Catalogues de traduction YAML (`messages.fr-fr.yaml`, `messages.en-gb.yaml`...) |
| `themes/` | Thèmes graphiques |
| `personnalisation/` | Fichiers propres à chaque installation : connexion à la base, clé `APP_SECRET`, configuration, modules |
| `tests/` | Tests de fumée (`symfony_smoke.php`, `api_smoke.php`) |
| `bin/console` | Console Symfony |

Les dossiers `compte/` et `reservation/` de GRR 4 ont été supprimés.

:::warning
Ne modifiez pas les fichiers du cœur de GRR pour une installation particulière : vos changements seraient perdus à la mise à jour. Utilisez le dossier `personnalisation/` et les [modules](../modules/index.md).
:::

## 2 - Règles d'écriture

* **En-tête de fichier :** chaque fichier PHP de `include/` et `admin/` commence par un bloc de commentaire indiquant son nom, son rôle, la date de dernière modification, l'auteur et la licence GPL.
* **Code Symfony :** classes dans `src/Devome/Grr/`, chargées automatiquement (PSR-4). Les routes sont déclarées par attributs dans les contrôleurs.
* **Langue :** le code, les commentaires et les noms de variables sont majoritairement en français.
* **Textes affichés :** jamais en dur dans le code. Ajoutez la clé dans `translations/messages.fr-fr.yaml` (et les autres langues). Ce catalogue est la source unique : il sert à Symfony (`'ma_cle'|trans` dans Twig) et à `get_vocab("ma_cle")` dans le code GRR historique.
* **Réglages :** lisez un paramètre de l'application avec `Settings::get("nom_du_parametre")`.
* **Tables :** préfixez toujours le nom des tables avec la constante `TABLE_PREFIX` (`TABLE_PREFIX."_entry"`).

### Préfixes des variables globales

Les variables globales de GRR sont regroupées par familles, reconnaissables à leur préfixe :

| Préfixe | Famille | Défini dans | Exemples |
| :------ | :------ | :---------- | :------- |
| `$gc_` | **Configuration** : options techniques de l'installation | `include/config.inc.php` | `$gc_upload_Module`, `$gc_modulesActifs`, `$gc_csrf_mode`, `$gc_codeMaj`, `$gc_TailleMaxDocResa` |
| `$gm_` | **Informations de GRR** : version, version de la base, prérequis PHP / MySQL, liste des tables | `include/misc.inc.php` | `$gm_version_grr`, `$gm_version_bdd`, `$gm_php_mini`, `$gm_liste_tables` |
| `$gx_` | **Clés secrètes** propres à l'installation | `personnalisation/connect.inc.php` | `$gx_cleSecrete` (chiffrement des mots de passe enregistrés dans la configuration : SMTP, LDAP...) |

* **`$gc_`** : ne modifiez pas `include/config.inc.php`, il est remplacé à chaque mise à jour. Pour changer une valeur, redéfinissez la variable dans `personnalisation/configperso.inc.php` : ce fichier est chargé à la fin de `config.inc.php` et ses valeurs remplacent celles par défaut.
* **`$gm_`** : valeurs fixées par chaque version de GRR, en lecture seule. Ne les redéfinissez jamais.
* **`$gx_`** : ne quittent jamais le serveur et ne sont jamais enregistrées en base. Ne modifiez pas `$gx_cleSecrete` après avoir enregistré un mot de passe dans la configuration : il ne pourrait plus être déchiffré.

Une nouvelle variable globale doit utiliser le préfixe de sa famille.

## 3 - Base de données

Les accès à la base passent par les fonctions de `include/mysql.inc.php` :

| Fonction | Rôle |
| :------- | :--- |
| `grr_sql_query($sql, $types, $params)` | Requête de lecture, renvoie un résultat |
| `grr_sql_query1($sql, $types, $params)` | Renvoie la première valeur de la première ligne |
| `grr_sql_command($sql, $types, $params)` | Requête d'écriture, renvoie le nombre de lignes modifiées (-1 en cas d'erreur) |
| `grr_sql_in($valeurs, $type)` | Prépare une clause `IN (?, ?, ...)` pour une liste de valeurs |
| `grr_sql_row($res, $i)` / `grr_sql_count($res)` | Lecture d'une ligne / nombre de lignes |

Utilisez des **requêtes préparées** dès qu'une valeur vient de l'extérieur (formulaire, URL, cookie, fichier importé, API). Les types suivent la syntaxe de mysqli (`i` entier, `s` chaîne, `d` décimal) :

```
$sql = "SELECT nom FROM ".TABLE_PREFIX."_utilisateurs WHERE login = ? AND etat = ?";
$res = grr_sql_query($sql, "ss", [$login, 'actif']);
```

## 4 - Sécurité

* **Données reçues :** récupérez les variables avec `SecuChaine::GetFormVarSecure($nom, 'int')` ou `SecuChaine::GetFormVarSecure($nom, 'string')`. Le type `string` encode le texte avec `htmlspecialchars()` (`SecuChaine::CleanInput()`) : la base contient donc du texte déjà encodé. Pour réafficher une valeur dans un champ de formulaire, utilisez `SecuChaine::DecodeInput()`.
* **Formulaires :** les formulaires sont envoyés en POST et protégés par un jeton CSRF. Dans un gabarit Twig, ajoutez `{{ csrf_champ() }}` dans le formulaire (ou `csrf_jeton()` pour un appel AJAX).
* **Actions par un lien (GET) :** le lien porte le jeton (`?csrf_jeton=...`). Le contrôle se déclenche à la première écriture en base : si l'action modifie ou efface un **fichier** avant, appelez d'abord `SecuCsrf::ControlerEcriture('UPDATE '.TABLE_PREFIX.'_setting');`, sinon le fichier serait modifié même sans jeton valide.
* **Droits :** en tête de contrôleur d'administration, vérifiez le niveau de l'utilisateur avec `SecuAccess::CheckAccess($niveau, $back)` (6 = administrateur général). D'autres fonctions de la classe `SecuAccess` vérifient les droits sur un domaine ou une ressource (`UserArea`, `UserResource`, `IsAllowedToModifyResa`...).
* **Affichage :** Twig échappe automatiquement ce qu'il affiche.
  * Pas de `|raw` par défaut. Pour garder les retours à la ligne : `{{ texte|nl2br }}`.
  * Pour du HTML saisi volontairement (éditeur, message d'accueil, CGU...), utilisez le filtre de nettoyage `|html_sur` plutôt que `|raw`.
  * Dans un bloc `<script>` : `{{ valeur|json_encode|raw }}`, **sans guillemets autour**.
  * Dans du HTML construit en PHP, passez chaque valeur dans `htmlspecialchars()`.
* **Chemins de fichiers :** n'incluez jamais un fichier dont le nom vient de l'utilisateur sans l'avoir filtré et comparé à une liste de valeurs autorisées.

Le guide complet est dans le dépôt : `docs/securite-affichage-twig.md`.

## 5 - Tests

Avant de proposer une modification, lancez les tests depuis la racine de GRR :

```
composer test
```

Ils sont aussi exécutés automatiquement par GitHub Actions à chaque _pull request_.

## 6 - Contribuer

1. Créez une branche à partir de `master` (ou de `GRR-4.6.X` pour un correctif de la 4.6).
2. Faites vos modifications en suivant les règles ci-dessus et vérifiez que les tests passent.
3. Proposez une _pull request_ sur https://github.com/JeromeDevome/GRR en décrivant le problème corrigé ou la fonctionnalité ajoutée.

Pour un bug ou une idée sans code, ouvrez une _issue_ avec le modèle « Rapport de bug » ou « Demande de fonctionnalité ou d'amélioration ».
