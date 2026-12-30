---
title: "Serveurs de mails"
sidebar_position: 1
---

### Envoi de mails automatiques

Dans un certain nombre de cas (création, modification ou suppression d'une réservation, modération…), GRR peut envoyer automatiquement des mails à certains utilisateurs. Cochez **Ne pas activer l'envoi automatique de mails** pour désactiver tous ces envois.

:::note
Certains hébergeurs désactivent l'envoi de mails depuis leurs serveurs. Dans ce cas, utilisez un serveur SMTP distant.
:::

### Paramètres du serveur d'envoi des mails

Trois choix :
* **L'envoi de mail est désactivé** ;
* **Utiliser la méthode « mail »** (serveur mail local) : si la fonction est désactivée sur le serveur, GRR le signale ; utilisez alors la méthode SMTP ;
* **Utiliser la méthode « smtp »** (serveur mail distant).

**Email expéditeur** et **nom de l'expéditeur** des mails automatiques.

#### Serveur SMTP

* **Serveur SMTP** et **port** du serveur SMTP ;
* **Utilisateur** et **mot de passe** : laissez le mot de passe vide pour conserver le mot de passe actuel ; une case permet de supprimer le mot de passe enregistré ;
* **Connexion chiffrée** : vide, ssl ou tls.

:::note
Nouveauté GRR 5 : le mot de passe SMTP est chiffré dans la base avec la clé `$gx_cleSecrete` de `personnalisation/connect.inc.php` (voir [Installation](../../../installation-et-mise-a-jour/installation/index.md)). Si cette clé change, le mot de passe ne peut plus être déchiffré et doit être ressaisi : le [tableau de bord](../../tableau-de-bord/index.md) le signale.
:::

#### Paramètres avancés

Réservés aux utilisateurs avertis :
* vérification du nom des pairs (défaut : true) ;
* profondeur de la chaîne de certificats (défaut : 3) ;
* autoriser les certificats autosignés (défaut : false) ;
* vérification du certificat SSL utilisé (défaut : true).

### Autres options

**Email de test** : envoie un mail de test pour vérifier la configuration.

**Mettre les destinataires en copie cachée** lorsqu'un message est adressé à plusieurs personnes. Les notifications contenant un [lien de désinscription](../personnalisation-mails/index.md#lien-de-désinscription) sont envoyées séparément à chaque destinataire.

**Activer les logs sur les mails** : les mails envoyés par GRR sont alors visibles dans le [Suivi des mails](../suivi-des-mails/index.md).
