---
title: "Statuses & Roles"
sidebar_position: 2
---

Each user has a status (visitor, user, user manager or administrator). In addition to their status, the user can have extra privileges (resource manager, area administrator…), granted individually or through a [group](../../administration/utilisateurs/groupes/index.md).

### a) Administrators

The administrator has access to all the features of the application: they manage the resources, the database and the other users. They can see everything, book, and modify or delete all bookings. They have access to all the GRR configuration settings.

### b) Restricted site administrators

When multisite mode is enabled, it is possible to define "sites", which group areas together, and site administrators.
In addition to their normal rights, the administrator of a site can fully manage it: creating, deleting and modifying an area or a resource, adding and removing booking managers and area administrators, managing automated emails.

### c) Restricted area administrators

An area administrator is basically a "user" (see below) to whom the administrator has given extra rights to administer one or more areas.

For the areas they administer, restricted administrators can:

* create, modify or delete resources;
* in the case of a restricted area, add or remove users authorised to access it;
* manage the list of users automatically notified by email when a resource is booked;
* manage the list of managers of each resource in the area (see below);
* enable or disable one or more booking types for the area;
* manage the additional fields of the area.

### d) Resource managers

A manager is basically a "user" (see below) to whom the administrator has given extra rights to manage one or more resources.

For the resources they are in charge of, managers can:

* delete or modify any booking (depending on the setting in _Reservations > Settings_);
* moderate bookings and approve booking requests;
* be notified by email when a resource is booked or when a booking is modified/deleted;
* mark a booking as currently in use (a specific symbol then appears in the booking cell on the schedules);
* make a resource temporarily unavailable (for maintenance, for example).

### e) Users

A user:
* can see bookings in public areas, book, and modify or delete their own bookings;
* can be notified by email when a resource is booked or when a booking is modified/deleted;
* can view the availability of the resources in public areas;
* can view booking details;
* has access to the "Research - Reports - Statistics" tool (depending on the settings);
* has access to their account to change their personal settings (password, email, phone numbers, default display…), according to the permissions given by the administrator.

For restricted areas, only the users designated by the administrator have access. They then have the same possibilities as in public areas.
By default, a user (or even a manager or a restricted area administrator) cannot make a booking in the past, nor modify or delete a past booking. Only the administrator can do so. It is however possible to allow it resource by resource.

### f) User managers

In addition to what a user can do, the user manager can:
* add users with the "user" or "visitor" status;
* modify a user with the "user" or "visitor" status (last name, first name, password, email, status, state);
* delete a user with the "user" or "visitor" status;
* process account creation requests;
* manage groups;
* view the connection logs.

### g) Visitors

A "visitor" can see the bookings in public areas (and in restricted areas depending on the configuration) as well as the booking details, but they cannot book, delete or modify a booking. Depending on the settings, the visitor may or may not have access to their account and to the "Research - Reports - Statistics" tool.
