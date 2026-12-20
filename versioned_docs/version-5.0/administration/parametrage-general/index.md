---
title: "Paramétrage général"
sidebar_position: 2
---

Menu **Général** de l'administration (administrateur général uniquement).

:::note
En GRR 5, cette page reprend une partie de l'ancienne « Configuration générale ». Les autres réglages ont rejoint les thèmes concernés :

| Ancien onglet (4.x) | Nouvel emplacement (5.0) |
| :--- | :--- |
| Contenu | Général, et [Réservations > Réglages](../reservations/reglages/index.md) (dates de début et de fin, calendriers) |
| Apparence | Général (thème, langue), [Réservations > Réglages](../reservations/reglages/index.md) (affichage des plannings) et [Authentification > Réglages](../authentification/reglages/index.md) (page de connexion) |
| Accès et droits | Général (accès à GRR), [Réservations > Réglages](../reservations/reglages/index.md), [Recherche et rapports](../reservations/recherche-et-rapports/index.md), [Réglages des comptes](../utilisateurs/reglages-des-comptes/index.md) |
| Interactivité | Général (liens email), [Réservations > Réglages](../reservations/reglages/index.md) (pop-up), [Système > Application interne](../systeme/application-interne/index.md) (tâches automatiques) |
| Fonctionnalités | [Réservations > Réglages](../reservations/reglages/index.md), [Authentification > Réglages](../authentification/reglages/index.md) (création de compte) |
| Sécurité / Connexions | [Authentification > Réglages](../authentification/reglages/index.md), [Réglages des comptes](../utilisateurs/reglages-des-comptes/index.md) (mot de passe), [Système](../systeme/index.md) (sauvegarde) |
| Modules | [Système > Modules](../systeme/modules/index.md), [Structure](../structure/index.md) (multisite), [Réservations > Réglages](../reservations/reglages/index.md) (jours cycle) |
:::

### Accès et droits

**Il est obligatoire de se connecter pour accéder au site** _(par défaut)_ : si ce n'est pas le cas, tout le monde peut consulter les réservations, mais la connexion reste obligatoire pour réserver ou modifier (voir [Accès à GRR](../../les-utilisateurs/acces-a-grr/index.md)).

**Rediriger les utilisateurs en https** : redirige les adresses http vers https. Le serveur doit être configuré pour accepter le HTTPS avant d'activer cette option. Il est préférable de faire cette redirection dans la configuration du serveur web.

**Sites autorisés à afficher GRR dans un cadre (iframe)** : laissez vide pour interdire l'affichage de GRR dans un cadre sur un autre site (protection contre le détournement de clic). Sinon, indiquez les adresses des sites autorisés, séparées par un espace, par exemple `https://www.mon-site.fr https://*.mon-site.fr`.

:::warning
`*` autorise tous les sites : il n'y a alors plus aucune protection contre le détournement de clic.
:::

### Configuration générale

**Nom de l'établissement** : affiché à divers endroits (page de connexion, bandeau…).

**Adresse (URL) exacte de GRR** : utilisée dans les mails (lien vers la réservation, réinitialisation du mot de passe…). Pour un maximum de compatibilité, elle doit se terminer par un « / » (exemple : `https://devome.com/GRR/`).
Cochez **Utiliser l'adresse ci-dessus pour certains liens** (notamment les liens « format imprimable ») ; sinon, GRR tente de déterminer lui-même l'adresse du site.

**Nom et prénom du gestionnaire du site** : utilisé pour la page contact.

**Adresse email du gestionnaire du site** et **adresse email du support technique** : pour saisir plusieurs adresses, séparez-les par des points-virgules (exemple : `exemple1@devome.com;exemple2@devome.com`).

**Fuseau horaire** :

:::note
Nouveauté GRR 5.
:::

Fuseau horaire dans lequel sont exprimées les dates et heures des réservations. Par défaut, GRR utilise celui de `config.inc.php`. L'heure actuelle de GRR est affichée pour contrôle.

### Apparence

**Choix d'un logo** : les formats supportés sont png, jpg et gif.

**Message personnalisé** : affiché juste en dessous du bandeau supérieur ; il peut contenir du texte mis en forme, des images, des couleurs.

**Langues disponibles** : langues proposées aux utilisateurs. GRR 5 est disponible en 12 langues : français (avec les variantes Belgique, Canada, Suisse et Luxembourg), anglais, allemand, espagnol, italien, portugais, grec, polonais, néerlandais, danois, finnois et suédois.

#### Choix des paramètres d'affichage par défaut

Ces paramètres s'appliquent aux utilisateurs qui n'ont pas eux-mêmes choisi leurs paramètres d'affichage.

**Choix du style/thème** : plusieurs thèmes de couleurs, dont un thème sombre et un thème à contraste renforcé. Le thème personnalisé se configure dans [Apparence > Gestion des couleurs](../apparence/gestion-des-couleurs/index.md).

**Choix de la langue par défaut** : parmi les langues disponibles.

Le bouton **Synchronisation** applique ces paramètres aux utilisateurs déjà créés.

### Configuration des liens email

* **Utiliser le formulaire d'envoi de mails** : un clic sur un « lien email » affiche un formulaire qui permet d'envoyer un mail au(x) destinataire(s) sans divulguer leur adresse.
* **Utiliser les balises « mailto »** : un clic sur un « lien email » ouvre le logiciel de messagerie de l'utilisateur avec le destinataire déjà renseigné (les adresses apparaissent alors en clair, mais un encodage limite leur récupération par les robots).

### Textes personnalisés

GRR utilise des fichiers de langue pour l'affichage. Vous pouvez substituer vos propres textes aux libellés officiels, sans modifier les fichiers de GRR, dans le dossier `personnalisation/langue` :
* `lang_subst.<langue>.php` pour tout GRR (par exemple `lang_subst.fr-fr.php`) ;
* `lang_subst_<id du domaine>_<langue>.php` pour un domaine seulement.
