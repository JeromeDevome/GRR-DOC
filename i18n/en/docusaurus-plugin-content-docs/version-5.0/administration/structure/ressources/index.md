---
title: "Resources"
sidebar_position: 3
---

A resource is something that can be booked (a room, a car, a projector, a person…). Each resource belongs to a single area.

Each resource has its own configuration, in addition to the settings of the area it is attached to.

:::note
Depending on the setting _Who can access the edit page of a resource?_ (see [Reservations > Settings](../../reservations/reglages/index.md)), the managers of the resource can also modify it.
:::

#### Miscellaneous information
* A **name**, displayed in the schedule and the statistics.
* A **description**, displayed below the name of the resource in the schedules.
* The **area** it is attached to.
* A **display order** in the menu and in the views that group all the resources of an area.
* **Who can see this resource** (and possibly book it depending on the rights granted)? If the area is restricted, this setting does not replace access to the area.
  * Anyone visiting the site, even if they are not logged in
  * Must be logged in, even as a simple visitor
  * Must be logged in and have the "user" status
  * Must be logged in and be at least manager of a resource
  * Must be logged in and be at least area administrator
  * Must be logged in and be a site administrator
  * Must be logged in and be a general administrator
* **Declare this resource temporarily unavailable**: this is shown on the schedules, and any new booking or modification becomes impossible (except for the administrator and the managers of the resource).
* **Restricted resource**: if the box is ticked, only authorised users can book this resource (see [Restricted resources](../../droits-d-acces/ressources-restreintes/index.md)).
* **Confidential bookings** _(new in GRR 5)_: in the schedules, the details of the resource's bookings are only visible to their beneficiary and to managers and administrators.
* **Make the presentation page of the resource visible** in the public interface: an icon appears in the schedule and opens the page (name, description, capacity, images).
* **Display the full description in the schedule title**: it is then displayed below the name and the description.
* **Full description** (visible in the presentation page): formatted text (list, bold, highlighting, table, link).

#### Images of the resource

:::note
New in GRR 5: several images per resource.
:::

Add one or more images for the presentation page (png, jpg, gif and webp formats). Choose the **main photo**; each image can be deleted individually.

#### Bookings

**For a new booking or the modification of a booking, the user specifies the start date/time and**:
- the duration of the booking,
- or the end date/time of the booking.

**Maximum number of people allowed in the room** (0 if it is not a room): for information only.

**Maximum number of reservations of this resource per user**: -1 by default, no restriction. The value 0 prevents any user from booking. A higher value limits the number of upcoming bookings.

_Example: the setting is 2. It is 1 February and the user has a booking on 7 February and another on 14 February: they cannot make a third booking on this resource. On 8 February, they will be able to make a new one._

**Maximum number of days beyond which the user cannot book or modify a booking** (-1 for no restriction).
_Example: a value of 30 means that a user can only book a resource up to 30 days in advance._

**Time in minutes below which the user cannot book or modify a booking** (0 for no restriction).
_Example: a value of 60 means that a user cannot book or modify a booking less than 60 minutes before it starts._

These limits do not apply to the managers of the resource or to the area administrators.

**Making provisional bookings**: enter a value other than 0 to enable this feature. The value is the maximum number of days the person booking has to confirm their booking. Unconfirmed bookings are deleted automatically (see [automatic tasks](../../systeme/application-interne/index.md)).

**Who can book on behalf of other users** (apart from administrators):
- nobody,
- only restricted administrators,
- the managers of the resource,
- all users.

A list of all GRR users and a field for external people are then displayed in the booking form (see [Owners and beneficiaries](../../../les-utilisateurs/proprietaires-et-beneficiaires/index.md)).

**Allow bookings in the past** as well as modifications/deletions of past bookings. If the box is not ticked, a user (or even a manager or a restricted administrator) cannot book in the past, nor modify or delete a past booking. Only the general administrator can do so.

**Do not allow users** (apart from managers and administrators) **to modify or delete their own bookings.**

#### Configuring the features

**Moderate the bookings of this resource**: a booking only takes effect once it has been approved by an area administrator or a manager of the resource. The beneficiary is notified of the decision by email (if email sending is enabled).

**Enable the "borrowed/returned resource" feature**: the booking details page then offers:
- The resource has been returned (also to be chosen if you do not use this feature);
- Mark the resource as borrowed as part of this booking;
- Mark the resource as borrowed as part of this booking and send a daily email notifying the delay;
- and: Immediately send a late notification email (not returned on time).

**Enable the "key management" feature**: the booking details page offers a "key borrowed" checkbox.

**Participants**:
* **Who can use the "participant" feature** when creating a booking;
* **Who can register as a participant**;
* **Default number of participants**.

The person making a booking sets a maximum number of participants; authorised users can then register.
_Example: a user books a room for a class and enters 10 participants; the first 10 users who click "I register" in the booking are registered._
The feature can be used for training courses, car sharing, competitions…

#### Colour in the schedules

:::note
New in GRR 5.
:::

**Use a colour specific to this resource**: if the option is enabled, the chosen background colour, text colour and icon colour replace those of the booking type in the schedules. A preview is displayed.
