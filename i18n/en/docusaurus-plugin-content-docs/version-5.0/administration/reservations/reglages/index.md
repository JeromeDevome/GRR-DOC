---
title: "Settings"
sidebar_position: 1
---

_Reservations > Settings_ page. It takes over a large part of the old "Access and rights", "Appearance", "Interactivity" and "Features" tabs of the general configuration.

## Access and rights

**Start and end of reservations**: no booking is possible outside these dates.

:::warning
Extending the range has no effect on existing bookings, but reducing it **deletes all bookings** outside the new range, **irreversibly**.
:::

:::tip
When the booking period is closed, administrators see an "Open booking dates" link in the schedule that leads to this setting. The [dashboard](../../tableau-de-bord/index.md) also reports a period that is closed or about to close.
:::

For the next three settings, the possible choices range from "anyone visiting the site, even if they are not logged in" to "must be logged in and be a general administrator", via visitor, user, manager of a resource, area administrator and site administrator.

* **Who has access to the description form of a resource?** (presentation page: description, capacity, images)
* **Who has access to a resource's booking details?** (booking popup or page, depending on the display setting below)
* **Who can access the edit page of a resource?** (at least manager of a resource)

### Deleting/modifying bookings

For users:
* A user cannot delete or modify a booking in progress, nor create a booking on a time slot that has already "started".
* A user can, under certain conditions, delete or modify a booking in progress (of which they are the beneficiary) and create a booking on a time slot that has already "started".
* A user can, under certain conditions, modify a booking in progress (of which they are the beneficiary), but cannot create or delete a booking on a time slot that has already "started".

For the managers of a resource:
* A manager cannot delete or modify the bookings of the resource, except those they made themselves.
* A manager can delete or modify any booking of the resource.

### Quotas

**Maximum number of bookings per user** (-1 for no restriction). This restriction applies to all resources combined. It does not apply if the user is a manager of the resource concerned. A maximum can also be set per area and per resource: the strictest restriction applies.

## Features

* **Direct date selection**: displays a date picker to go directly to the desired day.
* **Allow recurrence in bookings**: daily, weekly, monthly repetition…
  * **"Excluding public holidays" option** _(new in GRR 5)_: offers not to create bookings on [public holidays](../../calendriers/jours-feries/index.md);
  * **"Excluding school holidays" option** _(new in GRR 5)_: offers not to create bookings during [school holidays](../../calendriers/vacances/index.md).
* **Display room management by mail**: generates a PDF in the form of a letter, with the recipient's contact details and the booking information. It includes the logo and name of the organisation. This PDF cannot be edited in the administration.
* **Swap two reservations**: allows two bookings to be swapped, under certain conditions.
* **Drag and drop reservations** _(new in GRR 5)_: moving, stretching and, with the previous option, swapping bookings in the schedules. See [Drag and drop](../../../utilisation/glisser-deposer/index.md).
* **Cycle days**: enables the [Cycle days](../../calendriers/jours-cycle/index.md) module.

## Booking contact form

This form allows people to request a booking. Since GRR 5, requests are saved and approved by a manager: see [Booking requests](../../../utilisation/demandes-de-reservation/index.md).

* **Availability of the form**: disabled; enabled for people who are not logged in and for the visitor status; enabled for the visitor status (logged in) only. For people who are not logged in, access to GRR must not require login.
* **Email address of recipient**: several addresses possible, separated by semicolons (without spaces).
* **Send a copy to the user**.
* **Use the captcha**: limits submissions by bots; unnecessary on a server that is not open to the internet.
* **Type of bookings created from requests**: type given to the booking when a manager approves a request. If it is not allowed in the area of the resource, the default type of the area is used.
* **Text displayed before the form**.

## Performance

Enabling these options removes the "+" from the schedule when no time slot is available, but it can slow down the display depending on your configuration (number of resources, size of the time slots…):
* Calculate free slots in week view (all resources);
* Calculate free slots in month view;
* Calculate free slots in month view (all resources).

## Appearance

### Choosing the default display settings

These settings apply to users who have not chosen their own display settings.

* **Type of display for lists of areas and resources**: tree, drop-down list or buttons. Some are preferable depending on the number of areas and resources.
* **Default site, area and resource(s)**: check that users do have access to the chosen area.
* **Apply to all users**: applies these settings to users who have already been created.
* **Menu display** (calendar, areas and resources): on the left, at the top, or no menu (not recommended if you have several resources).

### Schedule display

* Display the legend;
* Display the icon legend _(new in GRR 5)_;
* Display the printer;
* Display the "Generate PDF" button;
* Show public holidays;
* Show school holidays;
* Number of calendars to display on each schedule;
* **Maximum number of bookings to display**: beyond this, some schedule views display "…".

### Displaying booking information in the day, week and month views

For each status, choose what is displayed in the booking cell, in the tooltip (on hover), or hidden.

|                        | Not logged in | Visitor | User | Resource manager | Administrator |
|:-----------------------|:------------:|:--------:|:------:|:-------------------------:|:--------------:|
| Beneficiary            | N/D/T | N/D/T | N/D/T | N/D/T | N/D/T |
| Creator _(new in GRR 5)_ | N/D/T | N/D/T | N/D/T | N/D/T | N/D/T |
| Times                  | N/D/T | N/D/T | D/T   | D/T   | D/T   |
| Short description      | N/D/T | N/D/T | N/D/T | N/D/T | N/D/T |
| Full description       | N/D/T | N/D/T | N/D/T | N/D/T | N/D/T |
| Type                   | N/D/T | N/D/T | N/D/T | N/D/T | N/D/T |

Key: N = not displayed, D = displayed, T = tooltip. Times always remain visible to logged-in users.

Additional options:
* **Open printable pages in a new window** of the browser;
* **Display of reservations in popup form** (otherwise, as a page);
* **Display confirmation pop-ups** after creating/modifying/deleting a booking.

### Displaying email links in the booking details pages

In the details pages, "email links" make it possible to contact the people who made the booking. Specify the user level from which these links are displayed.

## Booking form

* **Maximum height of the drop-down list of resources**.
* **Form layout**: standard (2 columns side by side) or centred form stacked vertically. The centred layout is better suited to mobile devices.

The "short description" and "full description" fields are now set per [area](../../structure/domaines/index.md).
