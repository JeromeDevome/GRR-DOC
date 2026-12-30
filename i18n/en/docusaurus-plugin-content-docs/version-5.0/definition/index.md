---
title: "Definitions"
sidebar_position: 2
---

Here are some definitions to help you understand the vocabulary used in GRR.

### Site
A site groups areas together, for example by geographical location. Sites are only available if multisite mode is enabled (see [Sites](../administration/structure/sites/index.md)).

### Area
An area is a set of resources. Some GRR screens also call it a "domain".
It is used to manage different rights and/or specific displays depending on the users.

### Restricted area
A restricted area is an area that is not accessible to users by default.

### Resource
A resource is something that can be booked, for example:
- a room;
- a vehicle;
- a piece of equipment;
- a person.

### Restricted resource
A restricted resource is a resource whose booking is limited.
Only authorised users (see [Restricted resources](../administration/droits-d-acces/ressources-restreintes/index.md)) can book it.

### Booking type
A booking type (class, meeting, training…) distinguishes bookings by colour in the schedules and in the statistics.

### Booking
A booking applies to one resource over a given period. A recurring booking creates a series of bookings. Some GRR screens use the word "reservation".

### Moderated booking
A moderated booking is a booking that requires a manager's approval before it is confirmed.

### Booking request
A booking request is made through the booking request form. It does not appear in the schedule until a manager has approved it.

### Owner
The owner of a booking is the person who creates it.

### Beneficiary
The beneficiary is the person for whom the booking is made.
They may or may not be the owner.

### Login
The login is a name unique to each user, used for:
- logging in to GRR;
- tracing actions.

It cannot be changed.

### User status
The user status defines the user's overall role in GRR:
- Visitor
- User
- User manager
- Administrator

### User privileges
In addition to their status, a user can have privileges on certain sites, areas or resources, which grant them extra rights.

### Group
A group brings users together. The rights given to a group apply to all its members.

### Token (API)
A token allows an external application to use the GRR REST API on behalf of a user, with that user's rights.
