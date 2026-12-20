---
title: "Réglages"
sidebar_position: 1
---

Page _Authentification > Réglages_. Elle reprend l'ancien onglet « Sécurité / Connexions » et l'apparence de la page de connexion.

## Accès et droits

**Désactiver les connexions** : la connexion devient impossible pour les utilisateurs, hormis les administrateurs, et les utilisateurs connectés sont automatiquement déconnectés. Si la connexion n'est pas obligatoire pour consulter le site, la consultation reste possible.

**Restriction des connexions via l'IP** : limite la connexion des utilisateurs (hors administrateurs) à certaines adresses IP. Si GRR est hébergé à l'extérieur de vos locaux, indiquez une IP publique ; sinon, les IP internes. Séparez les adresses par des points-virgules.

**Horaire de connexion** : restreint la connexion à une plage horaire (format HH:MM). Laissez vide pour ne pas restreindre. Les administrateurs ne sont pas concernés.

**Durée maximum d'inactivité** (en minutes) : temps d'inactivité au bout duquel un utilisateur est automatiquement déconnecté (60 minutes par défaut).

**Url de déconnexion** : après la déconnexion, le navigateur est redirigé vers cette adresse. Si le champ est vide, l'utilisateur est dirigé vers la page d'accueil ou vers la page de déconnexion, selon le paramétrage de l'accès à GRR.

### Blocage après plusieurs échecs

:::note
Nouveauté GRR 5.
:::

**Nombre d'échecs de connexion avant blocage** (5 par défaut, 0 = pas de blocage) et **durée du blocage** (en minutes, de 1 à 1440 ; 15 par défaut).

Après ce nombre d'échecs de connexion (base locale, LDAP, IMAP), l'identifiant est bloqué pendant la durée indiquée, **uniquement depuis l'adresse IP d'où viennent les échecs** : l'utilisateur peut toujours se connecter depuis une autre adresse.

## Apparence

**Modèle de la page de connexion** :
1. **Centré** : style historique de GRR, simple et épuré ;
2. **À droite** : style moderne et professionnel.

**Gros titre de la page de connexion** et **message d'avertissement de la page de connexion**.

Affichage ou non du **logo** et du **nom de l'établissement**, et **image de la page de connexion** (modèle « À droite » uniquement).

## Demande de création de compte

Permet aux personnes non connectées de demander la création d'un compte, par un lien sur la page de connexion. Elles renseignent une fois leur nom, prénom, email et mot de passe. Le gestionnaire des utilisateurs ou l'administrateur valide ensuite ou non la demande, en attribuant un identifiant et un statut (voir [Demandes de compte](../../utilisateurs/demandes-de-compte/index.md)).

:::warning
Activez l'envoi des mails : sinon, l'utilisateur ne pourra pas recevoir son identifiant.
:::

**Format de l'identifiant proposé** : NOM, NOM.PRENOM, NOMPRENOM, PRENOM, P.NOM, PNOM, PR.NOM, PRENOM.NOM, PRENOMNOM ou email. Le gestionnaire peut le modifier avant de valider.

**Statut par défaut** : visiteur ou usager. Le gestionnaire choisit au moment de la validation et pourra toujours le modifier ensuite.

**Utiliser le captcha** : limite les demandes par des robots ; inutile sur un serveur qui n'est pas ouvert sur internet.

## Réinitialisation du mot de passe

:::note
Nouveauté GRR 5.
:::

**Réinitialisation du mot de passe par l'utilisateur** : permet aux utilisateurs locaux actifs de réinitialiser eux-mêmes leur mot de passe depuis la page de connexion. Un lien à durée limitée, utilisable une seule fois, est envoyé à l'adresse mail de leur compte (voir [Mon compte](../../../utilisation/mon-compte/index.md)).

Conditions :
* l'envoi des mails doit être configuré ;
* l'adresse de GRR (« Adresse (URL) exacte de GRR » du [paramétrage général](../../parametrage-general/index.md)) doit être renseignée.

L'utilisateur saisit son identifiant ; si l'option **L'adresse mail doit être unique** est activée dans les [réglages des comptes](../../utilisateurs/reglages-des-comptes/index.md), il peut aussi saisir son adresse mail.

**Durée de validité du lien** (en minutes, de 5 à 1440 ; 60 par défaut).

**Utiliser le captcha**.

Un lien mène au modèle du mail de réinitialisation, dans [Personnalisation mails](../../notifications/personnalisation-mails/index.md).

## Règles des mots de passe

Les règles de complexité des mots de passe se règlent dans [Utilisateurs > Réglages des comptes](../../utilisateurs/reglages-des-comptes/index.md).
