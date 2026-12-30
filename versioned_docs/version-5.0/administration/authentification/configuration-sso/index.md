---
title: "Configuration SSO"
sidebar_position: 3
---

GRR peut fonctionner avec un service d'authentification unique (SSO).

### a) Environnement SSO

Choisissez l'environnement :
* ne pas activer la prise en compte d'un SSO ;
* environnement **CAS** (Central Authentication Service) ;
* environnement **Lemonldap** ;
* **authentification HTTP**.

:::note
L'environnement **Lasso** (ID-FF 1.2 ou SAML 2.0) est supprimé en GRR 5. Pour SAML, utilisez l'authentification HTTP avec un module Apache comme `mod_auth_mellon`.
:::

Selon votre choix, les paramètres correspondants sont proposés. Pour chaque environnement, l'activation consiste à choisir le **statut par défaut des utilisateurs importés** (visiteur ou usager) à leur première connexion.

### b) Paramétrage CAS

* **Serveur CAS** : adresse de votre serveur SSO (IP ou nom, de la forme nom.du.serveur.fr) ;
* **Port** : port du CAS (souvent 8443) ;
* **Racine** : peut être vide ou une chaîne (souvent `cas`) ;
* **Version du protocole CAS**.

Si le serveur hébergeant GRR est derrière un proxy, il peut être nécessaire de renseigner l'**adresse IP** et le **port** du serveur proxy.

Options CAS :
* rediriger un utilisateur non authentifié vers la page d'accueil de GRR plutôt que vers le portail CAS ;
* **attributs CAS** à faire correspondre avec les champs de GRR (nom, prénom, email, langue, code et libellé de la fonction) : le serveur CAS doit aussi être configuré pour les transmettre ;
* afficher l'interface de [correspondances SSO](../correspondances-sso/index.md) (fonction de l'utilisateur → statut GRR).

### c) Authentification HTTP

Indiquez les champs à utiliser pour le nom, le prénom et l'email de l'utilisateur. Vous pouvez aussi **attribuer un statut à un nom de domaine** : les nouveaux utilisateurs dont l'adresse email appartient à ce domaine (exemple : `mon-domaine.fr`) reçoivent le statut choisi.

### d) Paramètres divers

* masquer le lien « Se déconnecter » du bandeau pour les personnes authentifiées par SSO ;
* empêcher les utilisateurs externes de modifier leur nom, prénom et email dans GRR ;
* afficher dans le bandeau un lien « Portail d'accueil » vers l'adresse indiquée.
