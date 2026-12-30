---
title: "Import"
sidebar_position: 5
---

:::note
New in GRR 5: a single import tool for bookings, users, groups and booking types. It replaces the old CSV import pages (room occupancy, UnDeuxTemps, users, eLycée).
:::

:::warning
Backing up the database before importing is recommended.
:::

The file must be in CSV format. If the file contains accented characters, encode it in UTF-8.

### Step 1: choosing the import

* **What do you want to import?** Bookings, users, groups or booking types.
* **Which import format?**
  * **GRR standard**: for all types of import;
  * **eLycée**: for users;
  * **UnDeuxTemps**: for bookings (room timetable).
* **File** to import.
* **Field separator** (`;` by default) and **multi-value field separator** (`,` by default, for example for several groups).
* **Ignore the first line** (header line): it is shown at the next step but is not imported.

A box lists the fields available for the chosen import, the mandatory fields and a sample CSV file.

### Step 2: checking the columns

The first 10 lines of the file are shown. For each column, choose the corresponding GRR field or "Ignore this column".

Fields available depending on the import:
* **Bookings**: start date, start time, end date, end time, resource, description, booking type…
* **Users**: login, last name, first name, status, email, password, authentication type, active, must change password, group(s), disable emails, comment…
* **Groups**: name, description, archive.
* **Booking types**: identifier (letter), name, order, background colour, text colour, icon colour, available for…

A unique field (for example a user's login) cannot be matched twice. If it already exists in GRR, the existing data is replaced by that of the file.

### Step 3: check before importing

All the lines of the file are shown with the matched columns. Each line indicates whether it is a **creation** or an **update**, and invalid lines are flagged with the reason for the error. The **button to import the valid lines** starts the import.

### Step 4: import completed

A summary shows the number of lines imported or updated, the invalid lines ignored and those that could not be saved.

### Importing an UnDeuxTemps timetable

This procedure imports the room timetable produced with the UnDeuxTemps software.

1. In UnDeuxTemps, "emploi du temps des salles" (room timetable) module, run a search without any criteria, then click the "Excel" button: UnDeuxTemps exports the whole weekly room occupancy file in CSV format.
2. In GRR, choose the import of **bookings** in **UnDeuxTemps** format, then enter the **import start day** and the **import end day** (within the booking opening dates).
3. Match the columns: day of the week, time (`8h00` or `8h00-9h30`), class or division, subject, teacher, room. The other columns of the UnDeuxTemps export are ignored.

Each row of the timetable becomes a **weekly booking** over the chosen period. Consecutive time slots of the same lesson are merged.

:::warning
Existing conflicting bookings are deleted.
:::

### Tips

* If you have resources with the same name in different areas, rename them before importing bookings.
* Execution time is generally limited by the server. To avoid an incomplete import, split large files into several smaller ones.
