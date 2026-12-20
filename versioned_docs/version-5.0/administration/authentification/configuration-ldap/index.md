---
title: "Configuration LDAP"
sidebar_position: 2
---

:::note
MyGRR Cloud : pour la sécurité de votre réseau, la connexion LDAP n'est pas disponible.
:::

Il est possible de se connecter à GRR en s'authentifiant auprès d'un annuaire LDAP. LDAP (Lightweight Directory Access Protocol) est un protocole permettant d'interroger un annuaire contenant des informations sur les utilisateurs (nom, login, email…).

La page « Configuration LDAP » permet d'activer et de configurer l'authentification LDAP. À son ouverture, GRR vérifie que PHP dispose du support LDAP. Si ce n'est pas le cas, un message en avertit l'administrateur, qui ne peut pas aller plus loin.

L'activation LDAP consiste à choisir le statut par défaut des utilisateurs venant de l'annuaire (« usager » ou « visiteur »).

Une fois LDAP activé, configurez le fichier `config_ldap.inc.php` du dossier `personnalisation`, de préférence avec l'assistant accessible depuis cette page (le dossier doit être accessible en écriture). L'assistant teste la connexion à l'annuaire.

:::note
Depuis GRR 5, le mot de passe de connexion à l'annuaire est enregistré chiffré dans `config_ldap.inc.php`, avec la clé `$gx_cleSecrete` de `connect.inc.php`. Si cette clé change, ressaisissez le mot de passe : le [tableau de bord](../../tableau-de-bord/index.md) le signale.
:::

Pour attribuer un statut selon la fonction de l'utilisateur dans l'annuaire, voir [Correspondances SSO](../correspondances-sso/index.md).
