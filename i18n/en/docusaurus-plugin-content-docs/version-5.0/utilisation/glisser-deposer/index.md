---
title: "Drag and drop"
sidebar_position: 3
---

:::note
New in GRR 5. The feature must be enabled in _Administration > Reservations > Settings > Features > Drag and drop reservations_. It is available from the user status upwards.
:::

The same rules apply as when modifying a booking: rights on the resource, conflicts, time limits, maximum duration… If the move is not allowed, the booking returns to its place.

### Moving a booking

Drag a booking to another time slot, another day or another resource. The duration of the booking is kept.

### Stretching a booking

In the **day** and **week** views, hover over the top or bottom edge of a booking: a handle appears. Drag it to change the start or end time. A preview shows the new time while you drag.

### Swapping two bookings

:::note
Also requires the _Swap two reservations_ option in the same settings.
:::

Drop a booking onto another booking: GRR offers to swap them. Each booking takes the resource and start time of the other, while keeping its duration. A window shows the situation before and after the swap and asks for confirmation.

The swap is refused if it creates a conflict with another booking, if you do not have the right to modify one of the two bookings, or if the booking being moved has already started or can no longer be modified (past date or time limit exceeded).

You can also swap from the details page of a booking, by choosing the booking to swap from a list.
