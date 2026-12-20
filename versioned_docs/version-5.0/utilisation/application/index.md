---
title: "Installer GRR comme application"
sidebar_position: 6
---

:::note
Nouveauté GRR 5.
:::

GRR peut être installé sur un ordinateur, une tablette ou un téléphone comme une application (PWA) : il s'ouvre alors dans sa propre fenêtre, depuis une icône du bureau ou de l'écran d'accueil.

Lorsque le navigateur le permet, les pages de GRR affichent une invitation « Installez GRR sur votre appareil » avec un bouton **Installer**. Sinon, l'installation se fait depuis le navigateur :

* **Windows (Edge)** : menu ⋯ puis « Applications > Installer ce site en tant qu'application » ;
* **Windows (Chrome)** : icône d'installation dans la barre d'adresse, ou menu ⋮ > « Caster, enregistrer et partager > Créer un raccourci » ;
* **Android (Chrome)** : menu ⋮ puis « Installer l'application » ou « Ajouter à l'écran d'accueil ».

:::warning
L'installation nécessite que GRR soit servi en **HTTPS** (ou sur `localhost`). Les pages de réservation ne sont pas mises en cache : une connexion réseau reste nécessaire.
:::
