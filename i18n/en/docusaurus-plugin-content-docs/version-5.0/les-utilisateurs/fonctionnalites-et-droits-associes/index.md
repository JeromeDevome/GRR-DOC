---
title: "Features and associated rights"
sidebar_position: 3
---

### Privileges

A user's privileges appear in the list of users (_Administration > Users > Users_) as letters:

    S: the user administers a site
    A: the user administers an area
    R: the user has access to a restricted area
    G: the user manages a resource
    U: the user manages users
    E: the user receives automated emails

A privilege can be given directly to the user or inherited from a [group](../../administration/utilisateurs/groupes/index.md) they belong to.

### Table of features by status and role

|Features|Administrators|Restricted site administrators _(multisite mode)_|Restricted area administrators|Resource managers|User managers|Users|Visitors|
|--- |:---: |:---: |:---: |:---: |:---: |:---: |:---: |
|General settings, calendars, notifications, appearance, authentication, system|X| | | | | | |
|Actions on the database (backup, restore, cleanup)|X| | | | | | |
|Creating, modifying and deleting users and groups|X| | | |X| | |
|Creating, modifying and deleting booking types|X| | | | | | |
|Creating, modifying and deleting areas|X|X (6)| | | | | |
|Enabling/disabling a booking type for an area|X|X (6)|X (4)| | | | |
|Creating, modifying and deleting resources|X|X (6)|X (4)| | | | |
|Managing rights (automated emails, access to restricted areas, appointing managers)|X|X (6)|X (4)| | | | |
|Creating, modifying and deleting additional fields|X|X (6)|X (4)| | | | |
|Bulk bookings, deletion by date|X|X (6)|X (4)| | | | |
|Moderating bookings and approving booking requests|X|X (6)|X (4)|X (1)| | | |
|Marking a booking as currently in use|X|X (6)|X (4)|X (1)| | | |
|Making a resource temporarily unavailable|X|X (6)|X (4)|X (1)| | | |
|Creating bookings|X|X|X|X|X|X| |
|Modifying and deleting bookings|X|X|X (4)|X (2)|X (3)|X (3)| |
|Managing one's own account|X|X|X|X|X|X|X (5)|
|Viewing bookings|X|X|X|X|X|X|X|
|Using the "Research - Reports - Statistics" tool|X|X|X (5)|X (5)|X (5)|X (5)|X (5)|

    (1) only the resources they manage.
    (2) only their own bookings or bookings on resources they manage.
    (3) only their own bookings and on available resources.
    (4) only for the areas they are in charge of.
    (5) depending on the settings.
    (6) only for the sites they are in charge of.

To check who has rights on an area or a resource, administrators have a rights view in the schedules (area administrators, managers, users notified by email, authorised users).
