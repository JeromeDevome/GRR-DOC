---
title: "Personnalisation mails"
sidebar_position: 3
---

Vous pouvez personnaliser le sujet et le texte des mails envoyés par GRR, pour chaque événement et chaque langue.
Le texte peut être mis en forme et utiliser des variables (voir ci-dessous).

### Les modèles

Un onglet par type de mail :

| Modèle | Envoyé lors de… |
| :--- | :--- |
| Test | l'envoi d'un mail de test |
| Création réservation | la création d'une réservation |
| Modification réservation | la modification d'une réservation |
| Suppression réservation | la suppression d'une réservation |
| Suppression réservation automatique | la suppression automatique d'une réservation (réservation sous réserve non confirmée…) |
| Réservation & Modération | une réservation en attente de modération |
| Décision de modération | l'acceptation ou le refus d'une réservation modérée |
| Retard | la notification de retard d'une ressource empruntée |
| Création compte | la création d'un compte par l'administration _(nouveauté GRR 5)_ |
| Demande compte | une demande de création de compte et sa décision |
| Demande réservation | une demande de réservation et sa décision _(nouveauté GRR 5)_ |
| Mot de passe oublié | la réinitialisation du mot de passe _(nouveauté GRR 5)_ |

:::note
Nouveauté GRR 5 : un modèle vide est remplacé par celui de la langue principale (par exemple fr-fr pour fr-ca), ou à défaut par celui de la langue par défaut du site. Le bouton **Réinitialiser ce modèle** rétablit le texte par défaut.
:::

### Les variables

Les variables s'écrivent entre des « % », par exemple :
> %ceciestunevariable%

Elles insèrent des éléments dynamiques : des paramètres de l'administration ou des informations de la réservation. Elles sont utilisables dans le sujet et dans le texte du mail. Les variables disponibles dépendent du type de mail.

#### a) Réservations

**domaine** : domaine de la réservation.

**ressource** : ressource de la réservation.

**ressourcedescription** : description de la ressource (paramètre de la ressource).

**ressourcecomment** : description complète de la ressource (paramètre de la ressource).

**ressourcecapacity** : capacité de la ressource (paramètre de la ressource).

**resanom** : brève description de la réservation.

**resadescription** : description complète de la réservation.

**resadatedebut** : date et heure de début de la réservation.

**resadatefin** : date et heure de fin de la réservation.

**resaduree** : durée de la réservation.

**resatype** : type de la réservation.

**resaperiodique** : informations sur la périodicité, sinon rien.

**resaconfirmation** : message et date limite de confirmation de la réservation, sinon rien.

**resachampsadditionnels** : champs additionnels de la réservation.

**logincompletbeneficiaire** : nom, prénom et email du bénéficiaire de la réservation.

**logincompletuser** : nom, prénom et email de la personne connectée.

**enattentemoderation** : affiche « (En attente de modération) » si c'est le cas, sinon rien.

**decisionmoderation** : texte indiquant si la réservation est acceptée ou refusée.

**decisionmotif** : réponse du modérateur.

**maildestinataire** : adresse mail à qui le retard est notifié.

**raisonmail** : raison de l'envoi du mail à cette adresse.

**urldetail** : lien vers la réservation (utilise le paramètre « Adresse (URL) exacte de GRR »).

#### b) Comptes

**nom** et **prenom** : nom et prénom de l'utilisateur.

**identifiant** : identifiant de l'utilisateur, ou identifiant créé si une demande de compte est acceptée.

**motdepasse** : mot de passe du compte (mail de création de compte).

**formnom**, **formprenom**, **formemail**, **formtelephone**, **formcommentaire** : nom, prénom, email, téléphone et commentaire saisis dans le formulaire (demandes de création de compte).

**lienreinit** : lien de réinitialisation du mot de passe.

**dureevalidite** : durée de validité du lien de réinitialisation.

#### c) Paramètres généraux

**nometablissement** : paramètre « Nom de l'établissement ».

**nomdusite** : paramètre « Gros titre de la page de connexion ».

**urlgrr** : paramètre « Adresse (URL) exacte de GRR ».

**webmasteremail** : paramètre « Adresse email du gestionnaire du site ».

#### d) Disponibilité des variables

La disponibilité de chaque variable selon le type de mail, et la version minimum de GRR requise, sont détaillées dans ce tableur : [Variables-Mails-GRR.xlsx](/grr-doc-assets/mails/personnalisation-mails/variables-mails-grr.xlsx).
