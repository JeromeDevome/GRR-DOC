---
title: "Types de réservation"
sidebar_position: 4
---

Les types de réservation permettent de différencier les réservations par des couleurs dans le planning et de simplifier les statistiques. Exemples : cours, réunion, formation.
**Attention :** les types de réservation ne sont pas des ressources !

Il est possible de définir jusqu'à 702 types (de A à Z, puis AA, AB… jusqu'à ZZ). Chaque type a :
* un identifiant (lettre) et un **nom** ;
* un **ordre d'affichage** dans les plannings et les listes ;
* une **disponibilité** : tous les utilisateurs, les gestionnaires et administrateurs, ou seulement les administrateurs ;
* une **couleur de fond**, une **couleur de texte** et une **couleur des icônes** (en hexadécimal), avec une prévisualisation.

Lorsqu'un type est créé, il est actif pour tous les domaines.

Ensuite, pour chaque domaine (action « types » de la page _Structure > Domaines et ressources_), il est possible d'activer ou de désactiver un ou plusieurs types, et de choisir le type sélectionné par défaut lors d'une nouvelle réservation. Un type décoché n'est plus proposé, mais les réservations existantes continuent d'apparaître sur les plannings avec ce type.

Le type de réservation est obligatoire dans la réservation.

:::note
Si vous ne souhaitez pas utiliser cette fonction, laissez un seul type de réservation : il sera sélectionné par défaut.
:::

:::info
Il n'est pas possible de supprimer tous les types, ni le type utilisé pour les réservations créées à partir des [demandes de réservation](../../../utilisation/demandes-de-reservation/index.md).
:::

Si des réservations utilisent un type qui n'existe plus dans la table des types, un avertissement le signale en haut de la page : recréez le ou les types manquants.

Les types peuvent aussi être créés par [import](../../reservations/importer/index.md).
