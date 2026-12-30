---
title: "Modules"
sidebar_position: 1
---

:::note
In GRR 5, the old "internal modules" are enabled elsewhere:
* **Multisite**: at the bottom of the _Structure > Areas and resources_ page (see [Structure](../../structure/index.md));
* **Cycle days**: in [Reservations > Settings](../../reservations/reglages/index.md), Features section.
:::

### Managing external modules

Modules add features to GRR. For each module, the list shows its name, description, version, author and licence, with the possible actions: **Install**, enable or disable, **Configure** (if the module has a configuration page).

GRR also checks for **module updates** _(new in GRR 5)_. Depending on the module, the list shows: up to date, update available (with the download link if provided), no version compatible with your version of GRR, or unable to check. Nothing is displayed for a module that is unknown to the GRR server. The [dashboard](../../tableau-de-bord/index.md) also reports modules to update.

:::note
The result is kept for 24 hours. This check queries an external server; to disable it, along with the check for GRR updates, add `$gc_Recherche_MAJ = 0;` to `personnalisation/configperso.inc.php`.
:::

Modules are available at: https://github.com/JeromeDevome/GRR-Modules (for example the import of French school holidays).

### Importing an external module

Select the module file (zip archive) to import it.

:::warning
We cannot guarantee that a module is compatible with GRR, nor the consequences of installing it (slowness, security vulnerability, bug…): be careful about where modules come from.
:::

Modules are installed in the `personnalisation/modules` folder. A module can add its own pages to the administration menu.

To write your own module, see [Development > Modules](../../../developpement/modules/index.md).
