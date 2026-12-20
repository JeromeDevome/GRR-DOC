---
title: "Configuration IMAP"
sidebar_position: 4
---

:::note
MyGRR Cloud : fonction non disponible pour le moment.
:::

Il est possible de se connecter à GRR en s'authentifiant avec un compte de messagerie IMAP ou POP3. Les fonctions IMAP de PHP doivent être disponibles sur le serveur ; sinon, la page l'indique et la configuration est impossible.

L'activation consiste à choisir le **statut par défaut** des utilisateurs (« usager » ou « visiteur »), ou à désactiver l'authentification IMAP/POP.

Paramètres :
* **nom de domaine IMAP/POP** ;
* **adresse du serveur IMAP/POP** et **numéro de port** (IMAP : 143, IMAP sécurisé : 993, POP3 : 110, POP3 sécurisé : 995) ;
* **IMAP ou POP** ;
* **SSL** : utiliser ou non SSL, ou forcer STARTTLS ;
* **certificat** : valider (par défaut) ou non le certificat du serveur (nécessaire si le serveur utilise un certificat auto-signé).

Un **test de connexion** permet de vérifier la configuration avec un identifiant et un mot de passe.

**Remarque :** l'authentification IMAP/POP ne permet pas de récupérer les informations de l'utilisateur (nom, prénom…) : il est invité à compléter son profil lors de sa première connexion.
