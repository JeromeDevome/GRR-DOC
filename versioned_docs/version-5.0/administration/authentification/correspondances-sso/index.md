---
title: "Correspondances SSO"
sidebar_position: 7
---

:::note
La page apparaît dans le menu si l'option _Afficher l'interface de mise en correspondance ldap / statut dans GRR_ est cochée dans la [configuration SSO](../configuration-sso/index.md).
:::

Cette page définit les correspondances entre le profil de l'utilisateur dans l'annuaire (sa fonction, transmise par un attribut) et le statut qu'il reçoit dans GRR lors de sa première connexion.

Pour ajouter une correspondance, indiquez :
* l'**identifiant du profil** dans l'annuaire ;
* le **libellé du profil** ;
* le **statut GRR** : visiteur, usager, gestionnaire des utilisateurs ou administrateur.

Les utilisateurs dont le profil n'a pas de correspondance reçoivent le statut par défaut du connecteur.
