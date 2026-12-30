---
title: "Modules"
sidebar_position: 1
---

:::note
En GRR 5, les anciens « modules internes » s'activent ailleurs :
* **Multisite** : en bas de la page _Structure > Domaines et ressources_ (voir [Structure](../../structure/index.md)) ;
* **Jours cycle** : dans [Réservations > Réglages](../../reservations/reglages/index.md), rubrique Fonctionnalités.
:::

### Gestion des modules externes

Les modules ajoutent des fonctionnalités à GRR. La liste présente pour chaque module son nom, sa description, sa version, son auteur et sa licence, avec les actions possibles : **Installer**, activer ou désactiver, **Configurer** (si le module a une page de configuration).

GRR recherche aussi les **mises à jour des modules** _(nouveauté GRR 5)_. Selon le module, la liste indique : module à jour, mise à jour disponible (avec le lien de téléchargement s'il est fourni), aucune version compatible avec votre version de GRR, ou vérification impossible. Rien n'est affiché pour un module inconnu du serveur de GRR. Le [tableau de bord](../../tableau-de-bord/index.md) signale aussi les modules à mettre à jour.

:::note
Le résultat est conservé 24 heures. Cette recherche interroge un serveur extérieur ; pour la désactiver, ainsi que celle des mises à jour de GRR, ajoutez `$gc_Recherche_MAJ = 0;` dans `personnalisation/configperso.inc.php`.
:::

Des modules sont disponibles sur : https://github.com/JeromeDevome/GRR-Modules (par exemple l'import des vacances scolaires françaises).

### Import d'un module externe

Sélectionnez le fichier du module (archive zip) pour l'importer.

:::warning
Nous ne pouvons pas garantir la compatibilité d'un module avec GRR, ni les conséquences de son installation (lenteur, faille de sécurité, bogue…) : soyez vigilant sur la provenance des modules.
:::

Les modules sont installés dans le dossier `personnalisation/modules`. Un module peut ajouter ses propres pages dans le menu de l'administration.

Pour écrire votre propre module, voir [Développement > Modules](../../../developpement/modules/index.md).
