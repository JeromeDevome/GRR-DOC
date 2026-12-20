---
title: "Suivis des mails"
---

Vous pouvez voir l'ensemble des mails envoyé par GRR (exportable sous différents formats). Par défaut GRR conserve 365 jours de logs pour être conforme avec la RGPD. Cette valeur peut être modifié via le fichier "configperso.inc.php" .

:::note
Cette fonction est activable/désactivable dans _Configuration générale => Sécurité / Connexions => Divers => Activer les logs sur les mails_
:::

Les logs des mails contiennent :

* Date et heure
* Expéditeur du mail
* Destinataire du mail
* Sujet
* Message

:::warning
Les logs sont ceux de GRR et nom du serveur SMTP, cela signifie uniquement que GRR a tenté (avec ou sans sucés) d'envoyer le mail.
:::

Vous pouvez à tout moment vider le journal des envois de mail via _Divers => Nettoyage BDD_
