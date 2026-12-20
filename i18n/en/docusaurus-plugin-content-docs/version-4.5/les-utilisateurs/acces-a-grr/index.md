---
title: "Accès à GRR"
---

L'administrateur a le choix entre deux types d'accès à l'application **GRR**, selon le paramétrage dans la configuration générale :

* **Accès libre en consultation :** il n'est alors pas nécessaire de se connecter pour consulter le planning des réservations. L'internaute a les mêmes possibilités qu'un « visiteur » connecté (hormis l'outil "Recherche & Stats"). Dans ce type de configuration GRR est accessible librement et vos ressources et les réservations sont alors visibles de tous.
* **Accès avec authentification _(Par défaut)_ :** il est obligatoire de se connecter pour accéder au site, même pour une simple consultation des réservations.

L'administrateur peut aussi restreindre l'accès à la connexion hors administrateur par _(Administration => Configuration générale => Sécurité / Connexions)_ :
* **IP :** Une liste d'IP privée ou public selon si GRR est hébergé en local ou en cloud. 
* **Horaires :** Une plage horaire où en dehors la connexion n'ai pas permise
* **Désactivation des connexions :** Désactive les connexions à tout les utilisateurs
