---
title: "SSO matches"
sidebar_position: 7
---

:::note
The page appears in the menu if the option to display the LDAP / GRR status matching interface is ticked in the [SSO configuration](../configuration-sso/index.md).
:::

This page defines the matches between the user's profile in the directory (their position, sent through an attribute) and the status they receive in GRR the first time they log in.

To add a match, enter:
* the **profile identifier** in the directory;
* the **profile label**;
* the **status in GRR**: visitor, user, user manager or administrator.

Users whose profile has no match receive the default status of the connector.
