---
title: "Booking a resource"
sidebar_position: 2
---

To book, click a free slot in the schedule (the "+") or the "Book" button.

### The booking form

Depending on the configuration, the form contains:

* **Booking on behalf of**: if you have the right to book for another user or an external person (see [Owners and beneficiaries](../../les-utilisateurs/proprietaires-et-beneficiaires/index.md));
* **Short description** and **Full description**: optional, mandatory or hidden depending on the [area](../../administration/structure/domaines/index.md) setting;
* **Start** and **End** (or **Duration**) of the booking, or the predefined slots of the area; "Full day" option;
* **Area** and **Resources**: several resources can be booked at once;
* booking **Type**;
* the **additional fields** of the area;
* the options of the resource: maximum number of participants, key status, confirmation letter, booking to be confirmed…
* the **recurrence**.

The form checks your input **live**: fields with errors and conflicts with other bookings are flagged before saving.

Mandatory fields are marked with an asterisk (*).

### Recurrence

If the administrator allows it, a booking can be repeated:
* every day;
* every week, or every 2, 3, 4 or 5 weeks (by choosing the days);
* every month on the same date, or on the same day of the week (for example the 2nd Tuesday of the month);
* every year on the same date;
* according to cycle days, if this module is active.

The **Excluding public holidays** and **Excluding school holidays** options (if enabled) avoid creating bookings on those days. Days in the calendar of days not available for booking are always skipped.

The area can limit the maximum duration of a recurrence (number of days between the first and last occurrence).

From the details page of a recurring booking, you can modify or delete the whole series, or delete the bookings after a given date.

### Moderated bookings and bookings to be confirmed

* On a **moderated** resource, the booking only takes effect once it has been approved by a manager of the resource or an administrator of the area. The beneficiary is notified of the decision by email. Pending bookings are gathered in a list that managers can sort and filter by column, to accept or refuse several at once.
* On a resource that accepts **provisional** bookings, the booking must be confirmed before the date indicated; otherwise, it is deleted automatically.

### Participants

If the resource allows it, the person creating the booking sets a maximum number of participants. Authorised users then register from the booking details page ("I register"); the manager can also register participants.

### Attached files

If the area allows it, files can be attached to a booking. Viewing and upload rights are defined per [area](../../administration/structure/domaines/index.md).

* **Accepted formats**: JPG, PNG, GIF and WebP images, and PDF documents.
* **Maximum size**: 5 MB per file by default. The server administrator can change it, in bytes, with `$gc_TailleMaxDocResa` in `personnalisation/configperso.inc.php`, within the limit accepted by PHP.
* **Viewing**: the file is downloaded from the booking details page. You must be logged in, have access to the details page and have the viewing right. A link sent to someone who does not have these rights does not work.
* **Adding or deleting** from the details page: you must be able to modify the booking and have the right to upload files.
