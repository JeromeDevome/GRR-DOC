---
title: "Tableau de bord"
sidebar_position: 1
---

:::note
Nouveauté GRR 5 : refonte complète du tableau de bord.
:::

Le tableau de bord est la page d'accueil de l'administration. Il présente l'activité de GRR sous forme de widgets :

| Widget | Contenu |
| :--- | :--- |
| Chiffres clés | Utilisateurs connectés, réservations du jour, éléments à traiter, anomalies |
| À traiter | Réservations à modérer, demandes de réservation et demandes de compte en attente |
| Anomalies | Points de configuration à corriger |
| Activité des 30 derniers jours | Nombre de réservations par jour |
| Prochaines réservations | Les réservations à venir |
| Réservations à modérer | Liste des réservations en attente de modération |
| Ressources les plus réservées | Classement des ressources |
| Dernières connexions | Derniers utilisateurs connectés |
| Derniers mails envoyés | Extrait du suivi des mails |
| Actualités DEVOME | Actualités de GRR |
| Informations | Version installée, dernière version disponible et modules à mettre à jour |
| Raccourcis | Accès rapides aux pages courantes |

### Anomalies

Le widget « Anomalies » signale notamment, avec un lien pour corriger :
* un dossier `installation` encore présent ;
* une connexion non sécurisée (HTTPS) ;
* une dernière sauvegarde de la base datant de plus d'un mois ;
* des dates d'ouverture des réservations fermées ou bientôt fermées ;
* une clé secrète `$gx_cleSecrete` absente ou trop courte, ou l'extension OpenSSL indisponible (les mots de passe de configuration restent alors en clair) ;
* un mot de passe SMTP ou LDAP qui ne peut plus être déchiffré (clé modifiée ou supprimée) ;
* une version de développement ou de démonstration.

### Personnaliser

Le bouton **Personnaliser** permet de :
* déplacer les widgets en les faisant glisser par leur titre ;
* changer leur largeur ;
* masquer un widget, ou en ajouter un ;
* **Réinitialiser** la disposition ;
* **Définir par défaut pour tous** : la disposition devient celle des autres administrateurs qui n'ont pas personnalisé leur tableau de bord.
