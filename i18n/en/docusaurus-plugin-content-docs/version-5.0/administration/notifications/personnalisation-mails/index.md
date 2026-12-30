---
title: "Email customisation"
sidebar_position: 3
---

You can customise the subject and text of the emails sent by GRR, for each event and each language.
The text can be formatted and can use variables (see below).

### Templates

One tab per type of email:

| Template | Sent for… |
| :--- | :--- |
| Email header and footer | all emails: texts added at the beginning and end of each one _(new in GRR 5)_ |
| Test | sending a test email |
| Reservation Creation | the creation of a booking |
| Reservation Modification | the modification of a booking |
| Reservation Cancellation | the deletion of a booking |
| Automatic Reservation Cancellation | the automatic deletion of a booking (unconfirmed provisional booking…) |
| Reservation & Moderation | a booking awaiting moderation |
| Moderation Decision | the acceptance or refusal of a moderated booking |
| Delay | the late notification for a borrowed resource |
| Account creation | the creation of an account by the administration _(new in GRR 5)_ |
| Account Request | an account creation request and its decision |
| Booking request | a booking request and its decision _(new in GRR 5)_ |
| Forgotten password | the password reset _(new in GRR 5)_ |

:::note
New in GRR 5: an empty template is replaced by that of the main language (for example fr-fr for fr-ca), or failing that by that of the site's default language. The **Reset this template** button restores the default text.
:::

### Email header and footer

New in GRR 5: the header and footer are added to all emails sent by GRR. They have no subject and are edited for each language.

Variables that can be used: `%nomdusite%`, `%nometablissement%`, `%urlgrr%`, `%webmasteremail%` and `%liendesinscription%`. By default, the header displays the name of the site; the footer displays the name of the site, the GRR address and the unsubscribe link.

:::note
Unlike the other templates, a header or footer that has been emptied is not replaced by that of another language: nothing is added to the emails. The only exception is that language variants (fr-ca, fr-be…) that have never been filled in follow the main language.
:::

### Unsubscribe link

New in GRR 5: the `%liendesinscription%` variable displays a link that lets the recipient stop receiving notifications, **without logging in**. It is placed in the default footer; if you remove it, the link is no longer offered.

1. The recipient clicks the link received;
2. they confirm their unsubscription on the page that opens;
3. GRR enables the **option that disables email sending to this user** in their record (in all the records, if several accounts have this address).

For them to receive notifications again, an administrator must untick this option in the [user record](../../utilisateurs/utilisateurs/index.md).

The link is only displayed:
* in booking notifications and the weekly reminder. Other emails (forgotten password, account creation or request, booking request…) are sent even after unsubscribing;
* if the recipient's address is that of a GRR account (an external person has no link);
* if the "Exact address (URL) of GRR" setting is filled in.

:::note
As the link is personal, a notification addressed to several people is sent separately to each of them.
:::

### Variables

Variables are written between "%" signs, for example:
> %thisisavariable%

They insert dynamic elements: administration settings or booking information. They can be used in the subject and in the text of the email. The variables available depend on the type of email. Their names are in French and must be used as they are.

#### a) Bookings

**domaine**: area of the booking.

**ressource**: resource of the booking.

**ressourcedescription**: description of the resource (resource setting).

**ressourcecomment**: full description of the resource (resource setting).

**ressourcecapacity**: capacity of the resource (resource setting).

**resanom**: short description of the booking.

**resadescription**: full description of the booking.

**resadatedebut**: start date and time of the booking.

**resadatefin**: end date and time of the booking.

**resaduree**: duration of the booking.

**resatype**: type of the booking.

**resaperiodique**: information about the recurrence, otherwise nothing.

**resaconfirmation**: message and deadline for confirming the booking, otherwise nothing.

**resachampsadditionnels**: additional fields of the booking.

**logincompletbeneficiaire**: last name, first name and email of the beneficiary of the booking.

**logincompletuser**: last name, first name and email of the logged-in person.

**enattentemoderation**: displays a message saying that the booking is awaiting moderation if that is the case, otherwise nothing.

**decisionmoderation**: text saying whether the booking is accepted or refused.

**decisionmotif**: the moderator's reply.

**maildestinataire**: email address to which the late notification is sent.

**raisonmail**: reason why the email was sent to this address.

**urldetail**: link to the booking (uses the "Exact address (URL) of GRR" setting).

#### b) Accounts

**nom** and **prenom**: last name and first name of the user.

**identifiant**: the user's login, or the login created if an account request is accepted.

**motdepasse**: account password (account creation email).

**formnom**, **formprenom**, **formemail**, **formtelephone**, **formcommentaire**: last name, first name, email, phone number and comment entered in the form (account creation requests).

**lienreinit**: password reset link.

**dureevalidite**: validity period of the reset link.

#### c) General settings

**nometablissement**: name of the organisation setting.

**nomdusite**: headline of the login page setting.

**urlgrr**: "Exact address (URL) of GRR" setting.

**webmasteremail**: email address of the site manager setting.

**liendesinscription**: link to unsubscribe from notifications (see [Unsubscribe link](#unsubscribe-link)), otherwise nothing.

#### d) Availability of the variables

The availability of each variable by type of email, and the minimum GRR version required, are detailed in this spreadsheet (in French): [Variables-Mails-GRR.xlsx](/grr-doc-assets/mails/personnalisation-mails/variables-mails-grr.xlsx).
