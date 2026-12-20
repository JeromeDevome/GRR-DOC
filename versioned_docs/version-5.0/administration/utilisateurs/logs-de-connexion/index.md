---
title: "Logs de connexion"
sidebar_position: 5
---

### Utilisateurs actuellement connectés

Vous voyez les utilisateurs actuellement connectés. Vous pouvez leur envoyer un mail ou les déconnecter (par exemple avant une maintenance).

### Journal des connexions

Le journal de toutes les connexions est exportable sous différents formats. Par défaut, GRR conserve 365 jours de logs de connexion, pour être conforme au RGPD. Cette durée peut être modifiée dans le fichier `personnalisation/configperso.inc.php`.

Les logs de connexion contiennent :
* le nom de l'utilisateur ;
* la date de début de session ;
* la fin de session (maximum) ;
* l'adresse IP ;
* le navigateur utilisé ;
* l'URL de provenance.

Dans le journal :
- les dates en rouge marquent les utilisateurs déconnectés automatiquement après un trop long délai d'inactivité ;
- les lignes en vert marquent les utilisateurs actuellement connectés (cela peut correspondre à une connexion close pour laquelle l'utilisateur ne s'est pas déconnecté correctement) ;
- les lignes en noir signalent une session close normalement.

:::note
Il est possible à tout moment de désactiver les connexions (_Authentification > Réglages > Désactiver les connexions_) : les utilisateurs, hormis les administrateurs, ne peuvent plus se connecter et ceux qui sont connectés sont déconnectés.
:::

Vous pouvez vider le journal des connexions dans _Système > [Nettoyage BDD](../../systeme/nettoyage-bdd/index.md)_.
