---
title: "Hooks"
sidebar_position: 3
---

A hook is a place in the GRR code where the active modules are called. At each call, GRR includes the `controleur.php` file of each active module, with two variables:

* `$identifiant_hook`: the name of the current hook,
* `$CtnHook`: the array in which the module places its result, `$CtnHook[$identifiant_hook]` (an empty string at first).

```
<?php
if (!function_exists('grr_sql_query'))
	exit;

if($identifiant_hook == "hookEditRoom1"){
	$CtnHook['hookEditRoom1'] .= "<p>Content added by my module</p>";
}
elseif($identifiant_hook == "hookReservation"){
	global $hookReservation;
	// ...
}
?>
```

Always add your content with `.=`: several modules can respond to the same hook.

## 1 - Display hooks

The module adds HTML to `$CtnHook[...]`, which is passed to the Twig template.

| Hook | Call | Display |
| :------- | :---- | :-------- |
| `hookLienConnexion1` | Login page | Below the login form (link to another login method for example) |
| `hookLienConnexion2` | Header, user not logged in | Replaces the "Log in" link if it is not empty (unless CAS SSO is active) |
| `hookLienConnexion3` | Header, user logged in | Replaces the login link if it is not empty |
| `hookEditRoom1` | Administration, modifying a resource | Block added below the resource form |
| `hookHeader1` | Page header (except printable version and hidden banner) | Passed to the template in `d.hookHeader1` |
| `hookHeader2` | Start of the header of each page | Passed to the template in `d.hookHeader2` |
| `hookPlanning1` | Schedule pages | Passed to the template in `d.hookPlanning1` |

:::note
`hookHeader1`, `hookHeader2` and `hookPlanning1` are not displayed by the templates supplied with GRR. They are mainly used to run a process each time a page is displayed; to display their content, add `{{ d.hookHeader1|raw }}` to a custom template.
:::

:::warning
HTML added by a module is displayed as is (`|raw`): escape each value with `htmlspecialchars()`.
:::

## 2 - Processing hooks

### hookReservation

Called for each event on a booking, whether or not automated emails are enabled. The context is in the global variable `$hookReservation`:

| Key | Content |
| :-- | :------ |
| `id` | Booking identifier (`_entry` table) |
| `action` | Type of event (see below) |
| `repeat_id` | Series identifier (recurrence), `0` if it is a single booking |

| `action` | Event |
| :------: | :-------- |
| 1 | Creation |
| 2 | Modification |
| 3 | Deletion |
| 4 | Automatic deletion |
| 5 | Booking awaiting moderation |
| 6 | Result of a moderation decision |
| 7 | Resource returned late |

* For a deletion, the hook is called **before** the deletion: the booking can still be read in the database.
* For a series, the hook is only called once per action within the same request.
* A module error is recorded in the PHP log and never blocks the booking.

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

Called each time `verif_auto_grr.php` runs (automatic tasks, to be run by a scheduled task). Useful for periodic processing: sending emails, synchronisation, cleanup... A module error is recorded in the PHP log without interrupting the other tasks.

### vocab

Lets a module add or replace interface texts. The module places a `key => text` array in `$CtnHook["vocab"]`, which is merged with the GRR translations:

```
if($identifiant_hook == "vocab"){
	if(!is_array($CtnHook["vocab"]))
		$CtnHook["vocab"] = array();
	$CtnHook["vocab"]["my_module_title"] = "Title of my module";
}
```

The text is then available with `get_vocab("my_module_title")`.

### hookAuthentification _(new in GRR 5.0)_

Lets a module authenticate a user with an external service. It is called at login when the login entered **does not exist** in the local database, before LDAP and IMAP.

The module reads the login and password entered in the global variable `$hookAuthentification` (`login`, `password`). If it accepts them, it places in `$CtnHook['hookAuthentification']` the login of an **existing** GRR account to open (for example an account associated with the external service's login):

```
if($identifiant_hook == "hookAuthentification"){
	global $hookAuthentification;
	$grrAccount = my_service_check($hookAuthentification['login'], $hookAuthentification['password']);
	if ($grrAccount != '')
		$CtnHook['hookAuthentification'] = $grrAccount; // login of an existing GRR account
}
```

* If no module accepts the login, the login process continues normally (LDAP, IMAP...).
* If the designated account does not exist or is inactive, the login fails.
* A module error does not open any session.
* The password is erased from the global variable after the call: do not keep it.
