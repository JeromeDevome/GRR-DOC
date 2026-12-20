---
title: "Points d'accroche"
sidebar_position: 3
---

Un point d'accroche (_hook_) est un endroit du code de GRR où les modules actifs sont appelés. À chaque appel, GRR inclut le fichier `controleur.php` de chaque module actif, avec deux variables :

* `$identifiant_hook` : le nom de l'accroche en cours,
* `$CtnHook` : le tableau dans lequel le module dépose son résultat, `$CtnHook[$identifiant_hook]` (une chaîne vide au départ).

```
<?php
if (!function_exists('grr_sql_query'))
	exit;

if($identifiant_hook == "hookEditRoom1"){
	$CtnHook['hookEditRoom1'] .= "<p>Contenu ajouté par mon module</p>";
}
elseif($identifiant_hook == "hookReservation"){
	global $hookReservation;
	// ...
}
?>
```

Ajoutez toujours votre contenu avec `.=` : plusieurs modules peuvent répondre à la même accroche.

## 1 - Accroches d'affichage

Le module ajoute du HTML dans `$CtnHook[...]`, qui est transmis au gabarit Twig.

| Accroche | Appel | Affichage |
| :------- | :---- | :-------- |
| `hookLienConnexion1` | Page de connexion | Sous le formulaire de connexion (lien vers un autre mode de connexion par exemple) |
| `hookLienConnexion2` | En-tête, utilisateur non connecté | Remplace le lien « Se connecter » s'il n'est pas vide (sauf si le SSO CAS est actif) |
| `hookLienConnexion3` | En-tête, utilisateur connecté | Remplace le lien de connexion s'il n'est pas vide |
| `hookEditRoom1` | Administration, modification d'une ressource | Bloc ajouté sous le formulaire de la ressource |
| `hookHeader1` | En-tête des pages (hors version imprimable et bandeau masqué) | Transmis au gabarit dans `d.hookHeader1` |
| `hookHeader2` | Début de l'en-tête de chaque page | Transmis au gabarit dans `d.hookHeader2` |
| `hookPlanning1` | Pages de planning | Transmis au gabarit dans `d.hookPlanning1` |

:::note
`hookHeader1`, `hookHeader2` et `hookPlanning1` ne sont pas affichés par les gabarits fournis avec GRR. Ils servent surtout à exécuter un traitement à chaque affichage de page ; pour afficher leur contenu, ajoutez `{{ d.hookHeader1|raw }}` dans un gabarit personnalisé.
:::

:::warning
Le HTML ajouté par un module est affiché tel quel (`|raw`) : échappez chaque valeur avec `htmlspecialchars()`.
:::

## 2 - Accroches de traitement

### hookReservation

Appelée à chaque événement sur une réservation, que les mails automatiques soient activés ou non. Le contexte est dans la variable globale `$hookReservation` :

| Clé | Contenu |
| :-- | :------ |
| `id` | Identifiant de la réservation (table `_entry`) |
| `action` | Type d'événement (voir ci-dessous) |
| `repeat_id` | Identifiant de la série (périodicité), `0` si la réservation est unique |

| `action` | Événement |
| :------: | :-------- |
| 1 | Création |
| 2 | Modification |
| 3 | Suppression |
| 4 | Suppression automatique |
| 5 | Réservation en attente de modération |
| 6 | Résultat d'une décision de modération |
| 7 | Retard dans la restitution d'une ressource |

* Pour une suppression, l'accroche est appelée **avant** la suppression : la réservation est encore lisible en base.
* Pour une série, l'accroche n'est appelée qu'une fois par action au cours d'une même requête.
* Une erreur du module est enregistrée dans le journal PHP et ne bloque jamais la réservation.

```
if($identifiant_hook == "hookReservation"){
	global $hookReservation;
	if (is_array($hookReservation) && $hookReservation['action'] == 1){
		$roomId = intval(grr_sql_query1("SELECT room_id FROM ".TABLE_PREFIX."_entry WHERE id = ?", "i", [intval($hookReservation['id'])]));
		// ...
	}
}
```

### hookTachesAuto

Appelée à chaque passage de `verif_auto_grr.php` (tâches automatiques, à lancer par une tâche planifiée). Utile pour un traitement périodique : envoi de mails, synchronisation, nettoyage... Une erreur du module est enregistrée dans le journal PHP sans interrompre les autres tâches.

### vocab

Permet à un module d'ajouter ou de remplacer des textes de l'interface. Le module dépose un tableau `clé => texte` dans `$CtnHook["vocab"]`, fusionné avec les traductions de GRR :

```
if($identifiant_hook == "vocab"){
	if(!is_array($CtnHook["vocab"]))
		$CtnHook["vocab"] = array();
	$CtnHook["vocab"]["mon_module_titre"] = "Titre de mon module";
}
```

Le texte est ensuite disponible avec `get_vocab("mon_module_titre")`.

### hookAuthentification _(nouveauté GRR 5.0)_

Permet à un module d'authentifier un utilisateur auprès d'un service externe. Elle est appelée lors de la connexion quand l'identifiant saisi **n'existe pas** dans la base locale, avant LDAP et IMAP.

Le module lit l'identifiant et le mot de passe saisis dans la variable globale `$hookAuthentification` (`login`, `password`). S'il les accepte, il place dans `$CtnHook['hookAuthentification']` le login d'un compte GRR **existant** à ouvrir (par exemple un compte associé à l'identifiant du service externe) :

```
if($identifiant_hook == "hookAuthentification"){
	global $hookAuthentification;
	$compteGrr = mon_service_verifie($hookAuthentification['login'], $hookAuthentification['password']);
	if ($compteGrr != '')
		$CtnHook['hookAuthentification'] = $compteGrr; // login d'un compte GRR existant
}
```

* Si aucun module n'accepte l'identifiant, la connexion continue normalement (LDAP, IMAP...).
* Si le compte désigné n'existe pas ou est inactif, la connexion échoue.
* Une erreur du module n'ouvre aucune session.
* Le mot de passe est effacé de la variable globale après l'appel : ne le conservez pas.
