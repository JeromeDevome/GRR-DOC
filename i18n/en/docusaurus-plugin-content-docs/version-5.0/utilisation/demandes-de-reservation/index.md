---
title: "Booking requests"
sidebar_position: 4
---

The booking request form allows people who are not logged in, or who have the visitor status, to request a booking without having the right to book themselves.

It is configured in _Administration > Reservations > Settings_, in the booking contact form section (see [Booking settings](../../administration/reservations/reglages/index.md)):
* the form can be disabled, open to people who are not logged in and to visitors, or reserved for logged-in visitors. For people who are not logged in, access to GRR must not require login;
* the email address of the recipient of the requests (several addresses separated by semicolons, without spaces);
* sending a copy to the requester;
* a captcha against bots;
* the type given to bookings created from requests;
* a text displayed before the form.

### Processing requests

:::note
New in GRR 5: requests are saved in GRR.
:::

Each request is saved and an email is sent to the recipient (and to the requester if the copy is enabled). The request **does not appear in the schedule** until it has been approved.

Managers see the number of pending requests in the **To do** menu of the banner. For each request, the list shows the requester, the resource, the time slot, the subject and the date received; a time slot that is already taken is flagged.

* **Approve** creates the booking (with the type defined in the settings, or the default type of the area) and notifies the requester by email.
* **Reject** rejects the request and notifies the requester by email; an optional reason is passed on to them.

The email sent can be customised in _Notifications > Email Customization_ ("Booking request" template).
