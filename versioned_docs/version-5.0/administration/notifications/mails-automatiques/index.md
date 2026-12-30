---
title: "Mails automatiques"
sidebar_position: 2
---

:::warning
Requiert l'activation et la configuration de l'envoi de mails dans [Serveurs de mails](../serveurs-de-mails/index.md). Si l'envoi est désactivé, la page l'indique avec un lien vers la configuration.
:::

Lorsqu'un utilisateur **réserve** une ressource, **modifie** ou **supprime** une réservation au nom d'un autre utilisateur, ce dernier (si son email est renseigné) en est averti automatiquement par mail.

Une option permet aussi d'envoyer systématiquement un mail de confirmation à l'utilisateur qui réserve, modifie ou supprime une réservation pour lui-même (dont il est bénéficiaire).

### Liste des utilisateurs prévenus par mail

Par ailleurs, lorsqu'un utilisateur réserve une ressource, modifie ou supprime une réservation, certains utilisateurs peuvent être prévenus par mail. Pour chaque ressource, désignez un ou plusieurs utilisateurs à prévenir (par exemple les gestionnaires de la ressource).

Cette page est accessible aux administrateurs de domaine pour les ressources de leurs domaines.

### Désinscription

Nouveauté GRR 5 : les notifications contiennent un lien permettant à l'utilisateur de ne plus les recevoir, sans se connecter (voir [Lien de désinscription](../personnalisation-mails/index.md#lien-de-désinscription)). Un utilisateur désinscrit reste dans la liste ci-dessus, mais ne reçoit plus de mail.

:::warning
Un gestionnaire ou un administrateur désinscrit ne reçoit plus les demandes de modération.
:::

Les textes des mails se modifient dans [Personnalisation mails](../personnalisation-mails/index.md).
