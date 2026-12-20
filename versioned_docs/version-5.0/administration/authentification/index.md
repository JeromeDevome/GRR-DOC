---
title: "Authentification"
sidebar_position: 10
---

Le menu **Authentification** regroupe :

* [Réglages](reglages/index.md) : restrictions de connexion, blocage après échecs, page de connexion, création de compte, réinitialisation du mot de passe ;
* les connexions externes : [LDAP](configuration-ldap/index.md), [SSO](configuration-sso/index.md), [IMAP](configuration-imap/index.md) (et [Azure AD](configuration-azure-ad/index.md), [Okta](configuration-okta/index.md) sur l'offre MyGRR) ;
* [Correspondances SSO](correspondances-sso/index.md), si l'option est activée.

## Connexions externes

Il est possible de connecter **GRR** à une autre solution pour gérer l'authentification.

Une fois un connecteur correctement configuré, deux types d'utilisateurs cohabitent :
* les utilisateurs gérés directement par GRR, dans sa base locale ;
* les utilisateurs venant de l'annuaire ou du service externe.

La fiche de chaque utilisateur indique son type d'authentification (« locale » ou « externe ») :
* un utilisateur « externe » ne peut pas changer son mot de passe dans GRR (il n'y est pas stocké) ;
* l'administrateur peut modifier tous les paramètres d'un utilisateur « externe » comme pour un utilisateur « local », à l'exception du mot de passe ;
* l'administrateur peut changer un utilisateur « externe » en utilisateur « local » ;
* GRR n'écrit aucune donnée dans les annuaires tiers : un accès en lecture seule suffit.

Concrètement, quand un utilisateur se connecte à GRR avec un identifiant et un mot de passe :
* GRR cherche si un utilisateur ayant cet identifiant existe dans sa base ;
* si oui, l'utilisateur est connecté ;
* sinon, c'est sa première connexion : GRR crée l'utilisateur « externe » en tentant d'importer son nom et son adresse email. Le mot de passe est laissé vide. Le statut (« usager » ou « visiteur ») est celui défini par défaut dans la configuration du connecteur, ou celui des [correspondances SSO](correspondances-sso/index.md). L'administrateur pourra ensuite modifier ces paramètres au cas par cas.

:::note
Si un utilisateur « local » existe déjà avec le même identifiant, l'import n'a pas lieu et la connexion échoue.
:::

Une fois connecté, l'utilisateur « externe » est traité comme les autres, avec la session de GRR : le connecteur n'est interrogé qu'au moment de la connexion. Les paramètres utilisés dans GRR (affichage par défaut, nom, prénom, email…) sont ceux de GRR.
