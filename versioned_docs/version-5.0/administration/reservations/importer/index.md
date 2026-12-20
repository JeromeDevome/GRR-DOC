---
title: "Importer"
sidebar_position: 5
---

:::note
Nouveauté GRR 5 : un seul outil d'import pour les réservations, les utilisateurs, les groupes et les types de réservation. Il remplace les anciennes pages d'import CSV (occupation des salles, UnDeuxTemps, utilisateurs, eLycée).
:::

:::warning
Une sauvegarde de la base de données est recommandée avant l'importation.
:::

Le fichier doit être au format CSV. Si le fichier comporte des caractères accentués, encodez-le en UTF-8.

### Étape 1 : choix de l'import

* **Que voulez-vous importer ?** Réservations, utilisateurs, groupes ou types de réservation.
* **Quel format d'importation ?**
  * **GRR standard** : pour tous les types d'import ;
  * **eLycée** : pour les utilisateurs ;
  * **UnDeuxTemps** : pour les réservations (emploi du temps des salles).
* **Fichier** à importer.
* **Séparateur de champs** (`;` par défaut) et **séparateur de champs à valeurs multiples** (`,` par défaut, par exemple pour plusieurs groupes).
* **Ignorer la première ligne** (ligne d'en-têtes) : elle est affichée à l'étape suivante mais n'est pas importée.

Un encadré rappelle les champs disponibles pour l'import choisi, les champs obligatoires et un exemple de fichier CSV.

### Étape 2 : vérifier les colonnes

Les 10 premières lignes du fichier sont affichées. Pour chaque colonne, choisissez le champ de GRR correspondant ou « Ignorer cette colonne ».

Champs disponibles selon l'import :
* **Réservations** : date de début, heure de début, date de fin, heure de fin, ressource, description, type de réservation…
* **Utilisateurs** : identifiant, nom, prénom, statut, email, mot de passe, type d'authentification, actif, doit changer le mot de passe, groupe(s), désactiver mails, commentaire…
* **Groupes** : nom, description, archiver.
* **Types de réservation** : identifiant (lettre), nom, ordre, couleur du fond, couleur du texte, couleur des icônes, disponible pour…

Un champ unique (par exemple l'identifiant d'un utilisateur) ne peut pas être associé deux fois. S'il existe déjà dans GRR, les données existantes sont remplacées par celles du fichier.

### Étape 3 : contrôle avant importation

Toutes les lignes du fichier sont affichées avec les colonnes associées. Chaque ligne indique s'il s'agit d'une **création** ou d'une **modification**, et les lignes invalides sont signalées avec la raison de l'erreur. Le bouton **Importer les lignes valides** lance l'import.

### Étape 4 : importation terminée

Un bilan indique le nombre de lignes importées ou mises à jour, les lignes invalides ignorées et celles qui n'ont pas pu être enregistrées.

### Import d'un emploi du temps UnDeuxTemps

Cette procédure importe l'emploi du temps des salles réalisé avec le logiciel UnDeuxTemps.

1. Dans UnDeuxTemps, module « emploi du temps des salles », lancez une recherche sans critère, puis cliquez sur le bouton « Excel » : UnDeuxTemps exporte tout le fichier d'occupation hebdomadaire des salles au format CSV.
2. Dans GRR, choisissez l'import des **réservations** au format **UnDeuxTemps**, puis indiquez le **jour de début** et le **jour de fin** d'importation (à l'intérieur des dates d'ouverture des réservations).
3. Associez les colonnes : jour de la semaine, horaire (`8h00` ou `8h00-9h30`), classe ou division, discipline, enseignant, salle. Les autres colonnes de l'export UnDeuxTemps sont ignorées.

Chaque ligne de l'emploi du temps devient une **réservation hebdomadaire** sur la période choisie. Les créneaux consécutifs d'un même cours sont fusionnés.

:::warning
Les réservations existantes en conflit sont supprimées.
:::

### Conseils

* Si vous avez des ressources portant le même nom dans différents domaines, renommez-les avant d'importer des réservations.
* Le temps d'exécution est en général limité par le serveur. Pour éviter une importation incomplète, découpez les gros fichiers en plusieurs fichiers plus petits.
