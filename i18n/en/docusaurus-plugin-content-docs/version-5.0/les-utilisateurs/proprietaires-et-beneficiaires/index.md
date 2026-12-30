---
title: "Owners and beneficiaries"
sidebar_position: 4
---

For each booking, **GRR** distinguishes between the owner of the booking (the person who made it) and its beneficiary (the person on whose behalf it was made).

Most of the time (default behaviour), the owner and the beneficiary are the same person.

However, it is possible to authorise users, resource by resource, to book (they are then the owners of the booking) on behalf of other users (who then become the beneficiaries of the booking).

#### Delegation

The general administrator always has this possibility, but they can delegate this right in the configuration of each [resource](../../administration/structure/ressources/index.md):
* only to the restricted administrators of the area,
* or to the managers of the resource (and to the restricted administrators of the area),
* or to all users of the resource.

By default, only the general administrator has this right.

#### Beneficiaries: GRR users or external people

Beneficiaries are generally users registered in GRR. However, it is also possible to book on behalf of external people. In this case, the person creating the booking has two extra fields in the booking form:
* a mandatory field for the beneficiary's first and last name,
* an optional field for the beneficiary's email address.

**Notes:**
* An external person cannot modify the booking made in their name.
* External people are people without an account in GRR. A user who authenticates through LDAP or SSO is therefore not an external person. But until they have logged in to GRR for the first time, they do not have an account yet and do not appear in the list of people on whose behalf bookings can be made.

#### How it works

* The owner of a booking, even if they are not its beneficiary, has the right to modify or delete it.
* Likewise, the beneficiary of a booking, even if they are not its owner, has the right to modify or delete it.
* When a user makes a booking on behalf of another user, or modifies or deletes a booking made on behalf of another user, a notification email is sent to the beneficiary (provided that automated emails are enabled and the beneficiary's email address is filled in).
