---
title: "Dashboard"
sidebar_position: 1
---

:::note
New in GRR 5: complete redesign of the dashboard.
:::

The dashboard is the home page of the administration. It presents GRR activity in the form of widgets:

| Widget | Content |
| :--- | :--- |
| Key figures | Logged-in users, bookings today, items to process, issues |
| To do | Bookings to moderate, pending booking requests and account requests |
| Issues | Configuration points to correct |
| Activity over the last 30 days | Number of bookings per day |
| Upcoming bookings | The bookings to come |
| Bookings to moderate | List of bookings awaiting moderation |
| Most booked resources | Ranking of resources |
| Latest logins | Last users who logged in |
| Latest emails sent | Extract from the email monitoring |
| DEVOME news | GRR news |
| Information | Installed version, latest version available and modules to update |
| Shortcuts | Quick access to common pages |

### Issues

The "Issues" widget reports in particular, with a link to correct them:
* an `installation` folder that is still present;
* an unsecured connection (HTTPS);
* a last database backup that is more than a month old;
* booking opening dates that are closed or about to close;
* a `$gx_cleSecrete` secret key that is missing or too short, or the OpenSSL extension being unavailable (configuration passwords then remain in clear text);
* an SMTP or LDAP password that can no longer be decrypted (key changed or deleted);
* a development or demonstration version.

### Customising

The **Customise** button lets you:
* move widgets by dragging them by their title;
* change their width;
* hide a widget, or add one;
* **Reset** the layout;
* **Set as default for everyone**: the layout becomes that of the other administrators who have not customised their dashboard.
