---
title: "Areas"
sidebar_position: 2
---

An area is a group of resources. By default, an area is accessible to everyone: its resources can be booked by users with the user or administrator status.

**Each area has its own properties.**

#### Miscellaneous information
* The **site** it belongs to _(multisite mode)_.
* A **name**, which identifies it to users.
* A **display order** in the menu and in the views that group several areas.
* **Restricted access** or not: if the area is restricted, users (except administrators) have no visibility of the area and its resources by default. Permissions are given in _Access rights > [Access to restricted areas](../../droits-d-acces/acces-aux-domaines-restreints/index.md)_.

#### Configuring the display of the schedules of this area's resources
* **Beginning of the week**: on weekly schedules, weeks start on this day.
* **Days to display**: multiple choice among the 7 days of the week. If, for example, the resources cannot be booked on Sundays, untick "Sunday".
* **Display format of time**: 12-hour or 24-hour.

#### Configuring the type of time slots

Two choices:
1. Booking slots are based on time _(default)_.
2. Booking slots are based on predefined titles.

:::warning
The two types of slot configuration are incompatible with each other: once confirmed, changing the type of slots **erases all the bookings** of the area.
:::

##### 1. Booking slots are based on time

* Start hour of the day: whole number between 0 and 23.
* End hour of the day: whole number between 0 and 23, greater than the start hour of the day.
* Number of minutes to add to the end hour of the day to get the actual end of a day: see the examples below.
* Smallest bookable block, in seconds (1800 seconds = 1/2 hour): see the examples below.
* Default duration of a booking, in seconds (multiple of the smallest bookable block).

> ###### Example 1:
> For bookings between 8:00 and 19:00, in 15-minute steps (900 seconds), the configuration is as follows:
>
> * Start hour of the day: 8
> * End hour of the day: 18
> * Number of minutes to add to the end hour of the day: 45
> * Smallest bookable block: 900

___

> ###### Example 2:
> For two slots, 8:00 - 14:00 and 14:00 - 20:00, i.e. 6-hour blocks (21600 seconds), the configuration is as follows:
>
> * Start hour of the day: 8
> * End hour of the day: 14
> * Number of minutes to add to the end hour of the day: 0
> * Smallest bookable block: 21600

##### 2. Booking slots are based on predefined titles

This is not the normal mode of operation of **GRR**. Only use it if the previous mode does not suit your case: slots of unequal length, which cannot be divided into equal blocks, or which do not cover the day evenly.

Enter the **number of time slots**, then the title of each one.

> ###### Example:
> * Slot 1: 8:10 - 9:00
> * Slot 2: 9:00 - 9:50
> * Slot 3: 10:05 - 10:55
> * Slot 4: 10:55 - 11:45
> * Slot 5: 11:45 - 12:35
> * …

#### Features

:::note
New in GRR 5: these settings are now made per area (they were previously common to the whole of GRR).
:::

**Filling in the "short description" field** in the booking form:
* optional;
* mandatory;
* the field contains the user's name by default.

**Filling in the "full description" field**:
* hidden;
* optional;
* mandatory.

**Attached file**: allows files to be added to the bookings of the area. Choose who can **view** the files and who can **upload** them (from a simple logged-in visitor to the general administrator). The upload right is also required to delete a file.

#### Advanced features

**Default area for the following client IP address**: imagine that **GRR** is hosted in the cloud and that you have 3 areas corresponding to 3 remote sites (Lille, Paris, Marseille). If you enter the IP address of the site for each area, a user logged in from Lille will first see the resources in Lille, and likewise for Paris and Marseille. The IP can be public or private depending on your installation; masks of the form 192.168.1.0/24 are accepted. The user must not have chosen a default area themselves.

#### Restrictions

These limits do not apply to administrators or to the managers of the area's resources.

* **Maximum number of bookings per user** in the area (-1 for no restriction).
* **Maximum duration of a booking**: in minutes if slots are based on time (one day = 1440 minutes), in days if slots are predefined (-1 for no restriction).
* **Maximum duration of a recurrence, in days** _(new in GRR 5)_: a value of 90 means that a recurring booking cannot span more than 90 days between the first and last occurrence. 0 = no recurrence; -1 = no restriction.

:::note
Days not available for booking are taken into account when calculating the duration of a booking. For example, if the limit is three days and the weekend is not available for booking, a booking from Friday morning to Monday evening is refused, because GRR considers that it lasts 4 days.
:::

#### Booking types of the area

From the list of areas, the "types" action lets you choose the [booking types](../types-de-reservation/index.md) valid in the area and the type selected by default for a new booking.
