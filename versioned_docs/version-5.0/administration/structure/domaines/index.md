---
title: "Domaines"
sidebar_position: 2
---

Un domaine est un groupe de ressources. Par défaut, un domaine est accessible à tous : ses ressources sont réservables par les utilisateurs ayant le statut usager ou administrateur.

**Chaque domaine a ses propres propriétés.**

#### Renseignements divers
* Le **site** auquel il appartient _(mode multisite)_.
* Un **nom**, qui le désigne auprès des utilisateurs.
* Un **ordre d'affichage** dans le menu et dans les vues regroupant plusieurs domaines.
* Un **accès restreint** ou non : si le domaine est restreint, les utilisateurs (hors administrateurs) n'ont par défaut aucune visibilité sur le domaine et ses ressources. Les autorisations se donnent dans _Droits d'accès > [Accès aux domaines restreints](../../droits-d-acces/acces-aux-domaines-restreints/index.md)_.

#### Configuration de l'affichage des plannings des ressources de ce domaine
* **Début de la semaine** : sur les plannings hebdomadaires, les semaines commencent par ce jour.
* **Jours à afficher** : choix multiple entre les 7 jours de la semaine. Si par exemple les ressources ne peuvent pas être réservées le dimanche, décochez « dimanche ».
* **Format d'affichage du temps** : 12 h ou 24 h.

#### Configuration du type de créneaux

Deux choix :
1. Les créneaux de réservation sont basés sur le temps _(par défaut)_.
2. Les créneaux de réservation sont basés sur des intitulés prédéfinis.

:::warning
Les deux types de configuration des créneaux sont incompatibles entre eux : un changement du type de créneaux entraîne, après validation, **l'effacement de toutes les réservations** du domaine.
:::

##### 1. Les créneaux de réservation sont basés sur le temps

* Heure de début de journée : valeur entière entre 0 et 23.
* Heure de fin de journée : valeur entière entre 0 et 23, supérieure à l'heure de début de journée.
* Nombre de minutes à ajouter à l'heure de fin de journée pour avoir la fin réelle d'une journée : voir les exemples ci-dessous.
* Plus petit bloc réservable, en secondes (1800 secondes = 1/2 heure) : voir les exemples ci-dessous.
* Durée par défaut d'une réservation, en secondes (multiple du plus petit bloc réservable).

> ###### Exemple 1 :
> Pour des réservations entre 8 h et 19 h, avec un pas de 15 minutes (900 secondes), la configuration est la suivante :
>
> * Heure de début de journée : 8
> * Heure de fin de journée : 18
> * Nombre de minutes à ajouter à l'heure de fin de journée : 45
> * Plus petit bloc réservable : 900

___

> ###### Exemple 2 :
> Pour deux créneaux, 8 h - 14 h et 14 h - 20 h, soit des blocs de 6 h (21600 secondes), la configuration est la suivante :
>
> * Heure de début de journée : 8
> * Heure de fin de journée : 14
> * Nombre de minutes à ajouter à l'heure de fin de journée : 0
> * Plus petit bloc réservable : 21600

##### 2. Les créneaux de réservation sont basés sur des intitulés prédéfinis

Ce n'est pas le mode normal de fonctionnement de **GRR**. Ne l'utilisez que si le mode précédent ne correspond pas à votre cas : créneaux de tailles inégales, qui ne se divisent pas en blocs égaux, ou qui ne couvrent pas uniformément la journée.

Indiquez le **nombre de créneaux**, puis l'intitulé de chacun.

> ###### Exemple :
> * Créneau 1 : 8h10 - 9h00
> * Créneau 2 : 9h00 - 9h50
> * Créneau 3 : 10h05 - 10h55
> * Créneau 4 : 10h55 - 11h45
> * Créneau 5 : 11h45 - 12h35
> * …

#### Fonctionnalités

:::note
Nouveauté GRR 5 : ces réglages se font désormais par domaine (ils étaient auparavant communs à tout GRR).
:::

**Remplissage de la rubrique « brève description »** dans le formulaire de réservation :
* facultatif ;
* obligatoire ;
* la rubrique contient, par défaut, le nom de l'usager.

**Remplissage de la rubrique « description complète »** :
* masquée ;
* facultatif ;
* obligatoire.

**Fichier joint** : autorise l'ajout de fichiers aux réservations du domaine. Choisissez qui peut **consulter** les fichiers et qui peut les **téléverser** (du simple visiteur connecté jusqu'à l'administrateur général). Le droit de téléverser est aussi exigé pour supprimer un fichier.

#### Fonctionnalités avancées

**Domaine par défaut pour l'adresse IP client suivante** : imaginons que **GRR** soit hébergé dans le cloud et que vous ayez 3 domaines correspondant à 3 sites distants (Lille, Paris, Marseille). Si vous indiquez pour chaque domaine l'adresse IP du site, un utilisateur connecté depuis Lille verra d'abord les ressources de Lille, et de même pour Paris et Marseille. L'IP peut être publique ou privée selon votre installation ; les masques de la forme 192.168.1.0/24 sont acceptés. L'utilisateur ne doit pas avoir choisi lui-même de domaine par défaut.

#### Restrictions

Ces limitations ne concernent pas les administrateurs ni les gestionnaires des ressources du domaine.

* **Nombre max. de réservations par utilisateur** dans le domaine (-1 si pas de restriction).
* **Durée maximale d'une réservation** : en minutes si les créneaux sont basés sur le temps (une journée = 1440 minutes), en jours si les créneaux sont prédéfinis (-1 si pas de restriction).
* **Durée maximale d'une périodicité, en jours** _(nouveauté GRR 5)_ : une valeur de 90 signifie qu'une réservation périodique ne peut pas s'étendre sur plus de 90 jours entre la première et la dernière occurrence. 0 = pas de périodicité ; -1 = pas de restriction.

:::note
Les journées hors réservation sont prises en compte dans le calcul de la durée d'une réservation. Par exemple, si la limite est de trois jours et que le week-end est hors réservation, une réservation du vendredi matin au lundi soir est refusée, car GRR considère qu'elle dure 4 jours.
:::

#### Types de réservation du domaine

Depuis la liste des domaines, l'action « types » permet de choisir les [types de réservation](../types-de-reservation/index.md) valides dans le domaine et le type sélectionné par défaut lors d'une nouvelle réservation.
