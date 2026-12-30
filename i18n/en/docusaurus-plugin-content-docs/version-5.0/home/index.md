---
title: "Home"
sidebar_position: 1
---

# GRR 5 documentation

:::info
Version 5 is under development. This documentation evolves along with it.
:::

GRR (_Gestion et Réservation de Ressources_) is a resource management and booking system.

GRR is particularly suited to managing and booking rooms and equipment, but it can also be used as a small shared calendar.

It is an adaptation of a PHP/SQL application released under the GPL licence: MRBS (http://mrbs.sourceforge.net). This adaptation is also under the GPL licence, and is therefore free of charge and open source.

## What's new in version 5

**Technical foundation**
* Gradual move to the **Symfony** framework: schedules, bookings, user accounts and reports are now served by Symfony.
* PHP 8.3 minimum, compatible up to PHP 8.6. The Apache `mod_rewrite` module is required.
* All SQL queries use prepared statements and all forms are protected against CSRF attacks.
* Configuration passwords (SMTP server, LDAP directory) are encrypted in the database.
* [Installation with Docker](../installation-et-mise-a-jour/installation-docker/index.md), in addition to the standard installation.
* 12 languages: French (with its Belgian, Canadian, Swiss and Luxembourg variants), English, German, Spanish, Italian, Portuguese, Greek, Polish, Dutch, Danish, Finnish and Swedish.

**Administration**
* New administration menu, grouped by theme (Structure, Calendars, Users, Access rights, Reservations, Notifications, Appearance, Authentication, System).
* [Dashboard](../administration/tableau-de-bord/index.md) customisable with widgets.
* Settings search field in the administration bar.
* The old tabs of the "General configuration" are now spread across the settings pages of each theme.
* Unified [import](../administration/reservations/importer/index.md): bookings, users, groups and booking types, with column matching and a check before importing.
* [Groups](../administration/utilisateurs/groupes/index.md) can be given rights (sites, areas, resources) that are passed on to their members.
* Time zone can be chosen in the administration.
* Update checks for [modules](../administration/systeme/modules/index.md).

**Bookings and schedules**
* [Drag and drop](../utilisation/glisser-deposer/index.md) for bookings: moving, stretching the start or the end, swapping two bookings.
* Redesigned booking form: input errors and conflicts are displayed live.
* Recurrence: "Excluding public holidays" and "Excluding school holidays" options, maximum recurrence duration per area.
* [Booking requests](../utilisation/demandes-de-reservation/index.md) saved in GRR and approved by a manager.
* Specific colour for a resource, several images per resource, confidential bookings.
* Icon legend and display of the person who created the booking on the schedules.
* Sorting and filters in the list of bookings to moderate.

**Accounts and security**
* [Password reset](../utilisation/mon-compte/index.md) by the user from the login page.
* Password complexity rules, blocking after several failed logins.
* [Update code](../installation-et-mise-a-jour/mise-a-jour-depuis-version-greater-than-4/index.md#the-update-code) required before updating the database.
* [Attached files](../utilisation/reservations/index.md#attached-files) of bookings accessible only to authorised people.
* Mobile and landline phone numbers in the user record, account creation email.
* [REST API](../administration/systeme/application-interne/index.md) for external applications.
* GRR can be installed as an [application](../utilisation/application/index.md) (PWA) on a computer or mobile device.

## Main features of GRR

* access to the shared management tool from any web browser;
* administration of several types of shared resources (rooms, cars, equipment…);
* management of the bookings of these resources (creation, modification, deletion, drag and drop);
* management of the type of access to a resource: restricted to certain users or not;
* recurring bookings;
* a calendar of days not available for booking;
* public holidays and school holidays, highlighted on the schedules and which can be copied to the calendar of days not available for booking;
* provisional bookings, to be confirmed before a set date;
* moderated bookings;
* bookings on behalf of other users or external people;
* additional fields defined area by area;
* "cycle days";
* fine-grained management of automated emails;
* delegation to users of the administration of certain sites or areas, and of the management of the bookings of certain resources;
* marking a booking as "currently in use" (borrowed resource);
* temporary unavailability of a resource, for maintenance for example;
* a presentation page with images for each resource;
* different views of the schedule (day, week, month, year);
* choice of the type of access to the application (login required or not for viewing);
* schedule display settings per area (start and end times of the day, smallest bookable block… or predefined slots);
* for each resource, a maximum number of days beyond which the user cannot book, and a time limit below which they can no longer book or modify;
* quick booking or release of full days on several resources in several areas;
* management of keys and participants;
* a REST API and installation as an application.
