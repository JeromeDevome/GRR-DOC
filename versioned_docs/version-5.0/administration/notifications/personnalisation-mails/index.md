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
| En-tête et pied de mail | tous les mails : textes ajoutés au début et à la fin de chacun _(nouveauté GRR 5)_ |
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

### En-tête et pied de mail

Nouveauté GRR 5 : l'en-tête et le pied sont ajoutés à tous les mails envoyés par GRR. Ils n'ont pas de sujet et se modifient pour chaque langue.

Variables utilisables : `%nomdusite%`, `%nometablissement%`, `%urlgrr%`, `%webmasteremail%` et `%liendesinscription%`. Par défaut, l'en-tête affiche le nom du site ; le pied affiche le nom du site, l'adresse de GRR et le lien de désinscription.

:::note
Contrairement aux autres modèles, un en-tête ou un pied vidé n'est pas remplacé par celui d'une autre langue : rien n'est ajouté aux mails. Seule exception, les variantes d'une langue (fr-ca, fr-be…) jamais renseignées suivent la langue principale.
:::

### Lien de désinscription

Nouveauté GRR 5 : la variable `%liendesinscription%` affiche un lien qui permet au destinataire de ne plus recevoir les notifications, **sans se connecter**. Elle est placée dans le pied par défaut ; si vous la retirez, le lien n'est plus proposé.

1. Le destinataire clique sur le lien reçu ;
2. il confirme sa désinscription sur la page qui s'ouvre ;
3. GRR active l'option **Désactiver l'envoi de mail à cet utilisateur** de sa fiche (de toutes les fiches, si plusieurs comptes ont cette adresse).

Pour qu'il reçoive à nouveau les notifications, un administrateur doit décocher cette option dans la [fiche de l'utilisateur](../../utilisateurs/utilisateurs/index.md).

Le lien s'affiche seulement :
* dans les notifications de réservation et le rappel hebdomadaire. Les autres mails (mot de passe oublié, création ou demande de compte, demande de réservation…) sont envoyés même après une désinscription ;
* si l'adresse du destinataire est celle d'un compte GRR (une personne extérieure n'a pas de lien) ;
* si le paramètre « Adresse (URL) exacte de GRR » est renseigné.

:::note
Le lien étant personnel, une notification adressée à plusieurs personnes est envoyée séparément à chacune.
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

**liendesinscription** : lien de désinscription des notifications (voir [Lien de désinscription](#lien-de-désinscription)), sinon rien.

#### d) Disponibilité des variables

La disponibilité de chaque variable selon le type de mail, et la version minimum de GRR requise, sont détaillées dans ce tableur : [Variables-Mails-GRR.xlsx](/grr-doc-assets/mails/personnalisation-mails/variables-mails-grr.xlsx).
