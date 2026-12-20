---
title: "Propriétaires et bénéficiaires"
sidebar_position: 4
---

Pour chaque réservation, **GRR** distingue le propriétaire de la réservation (celui qui a effectué la réservation) et le bénéficiaire de la réservation (celui au nom duquel la réservation a été effectuée).

La plupart du temps (fonctionnement par défaut), le propriétaire et le bénéficiaire sont une même personne.

Mais il est possible d'autoriser, ressource par ressource, des utilisateurs à réserver (ils sont alors propriétaires de la réservation) au nom d'autres utilisateurs (qui deviennent alors bénéficiaires de la réservation).

#### Délégation

L'administrateur général a toujours cette possibilité, mais il peut déléguer ce droit dans la configuration de chaque [ressource](../../administration/structure/ressources/index.md) :
* uniquement aux administrateurs restreints du domaine,
* ou bien aux gestionnaires de la ressource (et aux administrateurs restreints du domaine),
* ou encore à tous les utilisateurs de la ressource.

Par défaut, seul l'administrateur général dispose de ce droit.

#### Bénéficiaires : des utilisateurs de GRR ou bien des personnes extérieures

Les bénéficiaires sont en général des utilisateurs enregistrés dans GRR. Mais il est également possible de réserver au nom de personnes extérieures. Dans ce cas, le créateur de la réservation dispose de deux champs supplémentaires dans le formulaire de réservation :
* un champ obligatoire pour préciser les nom et prénom du bénéficiaire,
* un champ facultatif pour préciser l'adresse email du bénéficiaire.

**Remarques :**
* Une personne extérieure ne peut pas modifier la réservation faite à son nom.
* Les personnes extérieures sont des personnes sans compte dans GRR. Un utilisateur qui s'authentifie par LDAP ou SSO n'est donc pas une personne extérieure. Mais tant qu'il ne s'est jamais connecté à GRR, il n'a pas encore de compte et n'apparaît pas dans la liste des personnes au nom desquelles on peut réserver.

#### Règles de fonctionnement

* Le propriétaire d'une réservation, même s'il n'en est pas bénéficiaire, a le droit de la modifier ou de la supprimer.
* De même, le bénéficiaire d'une réservation, même s'il n'en est pas le propriétaire, a le droit de la modifier ou de la supprimer.
* Lorsqu'un utilisateur effectue une réservation au nom d'un autre utilisateur, ou modifie ou supprime une réservation faite au nom d'un autre utilisateur, un mail de notification est envoyé au bénéficiaire (à condition que l'envoi de mails automatiques soit activé et que l'email du bénéficiaire soit renseigné).
