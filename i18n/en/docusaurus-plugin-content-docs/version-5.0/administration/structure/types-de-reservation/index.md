---
title: "Booking types"
sidebar_position: 4
---

Booking types let you distinguish bookings by colour in the schedule and make statistics simpler. Examples: class, meeting, training.
**Caution:** booking types are not resources!

Up to 702 types can be defined (from A to Z, then AA, AB… up to ZZ). Each type has:
* an identifier (letter) and a **name**;
* a **display order** in the schedules and lists;
* an **availability**: all users, managers and administrators, or only administrators;
* a **background colour**, a **text colour** and an **icon colour** (in hexadecimal), with a preview.

When a type is created, it is active for all areas.

Then, for each area ("types" action on the _Structure > Areas and resources_ page), you can enable or disable one or more types, and choose the type selected by default for a new booking. An unticked type is no longer offered, but existing bookings continue to appear on the schedules with this type.

The booking type is mandatory in a booking.

:::note
If you do not want to use this feature, leave a single booking type: it will be selected by default.
:::

:::info
It is not possible to delete all the types, nor the type used for bookings created from [booking requests](../../../utilisation/demandes-de-reservation/index.md).
:::

If bookings use a type that no longer exists in the table of types, a warning at the top of the page reports it: recreate the missing type(s).

Types can also be created by [import](../../reservations/importer/index.md).
