---
title: "Mon compte"
sidebar_position: 5
---

Le lien « Gérer mon compte » du bandeau donne accès au compte de l'utilisateur. Les éléments modifiables dépendent des autorisations données par l'administrateur (voir [Réglages des comptes](../../administration/utilisateurs/reglages-des-comptes/index.md)).

### Mon compte

* **Identité** : identifiant et statut (non modifiables), nom et prénom.
* **Coordonnées** : email, téléphone mobile, téléphone fixe.
* **Changement du mot de passe** : l'ancien mot de passe est demandé. Les conditions à respecter (longueur, minuscules, majuscules, chiffres, caractères spéciaux, mots de passe courants interdits) s'affichent et se vérifient pendant la saisie. Indisponible pour les comptes externes (LDAP, SSO…).
* **Préférences d'affichage** : type d'affichage des listes de domaines et de ressources, site, domaine et ressource par défaut, thème (dont le thème sombre), langue. Le bouton « Valeurs par défaut » reprend les choix de l'administrateur.

### Mes réservations

Liste des réservations de l'utilisateur, y compris celles qui ont été supprimées. L'administrateur peut masquer cette page.

### Mes connexions

Historique des connexions de l'utilisateur. L'administrateur peut masquer cette page.

### Mot de passe oublié

:::note
Nouveauté GRR 5. À activer dans _Administration > Authentification > Réglages_.
:::

Le lien « Mot de passe oublié ? » de la page de connexion permet à un utilisateur local actif de réinitialiser lui-même son mot de passe :
1. il saisit son identifiant (ou son adresse mail, si les adresses mail sont uniques) ;
2. il reçoit un mail contenant un lien à usage unique et à durée limitée ;
3. il choisit son nouveau mot de passe.

Pour des raisons de sécurité, la page indique toujours qu'un mail a été envoyé, même si aucun compte ne correspond.

### Se désinscrire des notifications par mail

:::note
Nouveauté GRR 5.
:::

Les notifications de réservation et le rappel hebdomadaire contiennent un lien « Se désinscrire des notifications par mail » (sauf si l'administrateur l'a retiré). Cliquez dessus puis confirmez : il n'est pas nécessaire de se connecter.

Les mails liés à votre compte, comme la réinitialisation du mot de passe, continuent d'être envoyés. Pour recevoir à nouveau les notifications, contactez l'administrateur du site.

### Demande de création de compte

Si l'administrateur l'a activée, la page de connexion propose un lien pour demander la création d'un compte. Le demandeur renseigne son nom, son prénom, son email, son téléphone, un commentaire et son mot de passe. Un gestionnaire des utilisateurs valide ou refuse ensuite la demande (voir [Demandes de compte](../../administration/utilisateurs/demandes-de-compte/index.md)).
