---
title: "Accès à GRR"
sidebar_position: 1
---

L'administrateur a le choix entre deux types d'accès à GRR, dans _Administration > Paramétrage général > Accès et droits_ :

* **Accès libre en consultation :** il n'est pas nécessaire de se connecter pour consulter le planning des réservations. L'internaute a les mêmes possibilités qu'un « visiteur » connecté. GRR est alors accessible librement : vos ressources et les réservations sont visibles de tous. La connexion reste obligatoire pour réserver ou modifier une réservation.
* **Accès avec authentification _(par défaut)_ :** il est obligatoire de se connecter pour accéder au site, même pour une simple consultation des réservations.

L'administrateur peut aussi restreindre la connexion des utilisateurs (hors administrateurs) dans _Administration > Authentification > Réglages_ (voir [Réglages de connexion](../../administration/authentification/reglages/index.md)) :
* **IP :** une liste d'adresses IP, privées ou publiques selon que GRR est hébergé en local ou dans le cloud ;
* **Horaires :** une plage horaire en dehors de laquelle la connexion n'est pas permise ;
* **Désactivation des connexions :** désactive les connexions de tous les utilisateurs ;
* **Blocage après échecs :** après un nombre d'échecs de connexion, l'identifiant est bloqué temporairement depuis l'adresse IP d'où viennent les échecs.

Selon le paramétrage, la page de connexion peut aussi proposer :
* une **demande de création de compte** ;
* la **réinitialisation du mot de passe** par l'utilisateur ;
* des liens vers des pages ou des sites externes (voir [Pages divers](../../administration/apparence/pages-divers/index.md)) ;
* la page des [CGU](../../administration/apparence/cgu/index.md).

Enfin, l'accès peut passer par un annuaire ou un service d'authentification externe (LDAP, CAS SSO, IMAP…) : voir [Authentification](../../administration/authentification/index.md).
