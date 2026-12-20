---
title: "Demandes de réservation"
sidebar_position: 4
---

Le formulaire de demande de réservation permet à des personnes non connectées ou ayant le statut visiteur de demander une réservation, sans avoir le droit de réserver elles-mêmes.

Il se configure dans _Administration > Réservations > Réglages > Formulaire de contact pour réservation_ (voir [Réglages des réservations](../../administration/reservations/reglages/index.md)) :
* le formulaire peut être désactivé, ouvert aux personnes non connectées et aux visiteurs, ou réservé aux visiteurs connectés. Pour les personnes non connectées, l'accès à GRR ne doit pas exiger de connexion ;
* l'adresse mail du destinataire des demandes (plusieurs adresses séparées par des points-virgules, sans espace) ;
* l'envoi d'une copie au demandeur ;
* un captcha contre les robots ;
* le type donné aux réservations créées à partir des demandes ;
* un texte affiché avant le formulaire.

### Traitement des demandes

:::note
Nouveauté GRR 5 : les demandes sont enregistrées dans GRR.
:::

Chaque demande est enregistrée et un mail est envoyé au destinataire (et au demandeur si la copie est activée). La demande **n'apparaît pas dans le planning** tant qu'elle n'est pas validée.

Les gestionnaires voient le nombre de demandes en attente dans le menu **À traiter** du bandeau. La liste indique pour chaque demande le demandeur, la ressource, le créneau, le sujet et la date de réception ; un créneau déjà occupé est signalé.

* **Valider** crée la réservation (avec le type défini dans les réglages, ou le type par défaut du domaine) et prévient le demandeur par mail.
* **Refuser** rejette la demande et prévient le demandeur par mail ; un motif facultatif lui est transmis.

Le mail envoyé est personnalisable dans _Notifications > Personnalisation mails_ (modèle « Demande réservation »).
