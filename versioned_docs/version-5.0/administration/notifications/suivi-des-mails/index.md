---
title: "Suivi des mails"
sidebar_position: 4
---

Vous pouvez voir l'ensemble des mails envoyés par GRR (exportable sous différents formats). Par défaut, GRR conserve 365 jours de logs, pour être conforme au RGPD. Cette durée peut être modifiée dans le fichier `personnalisation/configperso.inc.php`.

:::note
Cette fonction s'active dans [Serveurs de mails](../serveurs-de-mails/index.md), option _Activer les logs sur les mails_. Si elle est désactivée, seuls les anciens envois sont listés.
:::

Les logs des mails contiennent :

* la date et l'heure ;
* l'expéditeur ;
* le destinataire ;
* le sujet ;
* le message.

Une notification contenant un [lien de désinscription](../personnalisation-mails/index.md#lien-de-désinscription) est envoyée séparément à chaque destinataire : elle apparaît sur une ligne par destinataire.

:::warning
Ces logs sont ceux de GRR et non ceux du serveur SMTP : ils indiquent seulement que GRR a tenté (avec ou sans succès) d'envoyer le mail.
:::

Les derniers mails envoyés apparaissent aussi dans un widget du [tableau de bord](../../tableau-de-bord/index.md).

Vous pouvez vider le journal des mails dans _Système > [Nettoyage BDD](../../systeme/nettoyage-bdd/index.md)_.
