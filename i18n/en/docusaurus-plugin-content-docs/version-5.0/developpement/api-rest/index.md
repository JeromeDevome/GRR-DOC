---
title: "REST API"
sidebar_position: 4
---

:::note
**New in GRR 5.0**
:::

The REST API allows an application (mobile application, internal tool...) to view the schedules and manage bookings **on behalf of a user**, with that user's usual rights. It is enabled in _(Administration => System => Internal application)_: see the [REST API](../../administration/systeme/application-interne/index.md) configuration page, which also gives the full list of endpoints.

This page supplements the configuration with what you need to know to write a client.

## 1 - Principles

* **Address:** `https://www.mysite.com/grr/api/v1/` (displayed on the configuration page).
* **HTTPS mandatory in practice:** the login, the password and then the token are sent in the requests.
* **Format:** requests and responses are in JSON (`Content-Type: application/json`).
* **Dates:** ISO 8601 format with time zone, for example `2027-01-15T14:00:00+01:00`.
* **Rights:** those of the logged-in user. An application can never do more than what the user can do in GRR.

## 2 - Authentication

### Obtaining a token

```
curl -X POST https://www.mysite.com/grr/api/v1/auth/token \
  -H "Content-Type: application/json" \
  -d '{"login": "jsmith", "password": "...", "device_name": "John phone"}'
```

Response (code 201):

```
{
  "data": {
    "token": "...",
    "token_type": "Bearer",
    "expires_at": "2027-02-14T10:00:00+01:00",
    "user": { ... }
  }
}
```

`device_name` is optional: it lets the user and the administrator recognise the device. The validity period of the token is set by the administrator (from 1 to 365 days).

### Using the token

Send the token in the `Authorization` header of each request:

```
curl https://www.mysite.com/grr/api/v1/me \
  -H "Authorization: Bearer <token>"
```

### Revoking a token

* `DELETE /auth/token`: revokes the token in use (logs out the device),
* `DELETE /auth/tokens`: revokes all the user's tokens.

GRR's login rules also apply to the API: logins disabled, login times, inactive account, mandatory password change. After several failures, attempts from the same IP address are blocked for a few minutes (code 429).

## 3 - Responses

The data is in `data`, additional information in `meta`:

```
GET /entries?from=2027-01-15T00:00:00+01:00&to=2027-01-22T00:00:00+01:00&room_id=4

{
  "data": [ ... ],
  "meta": { "from": "...", "to": "...", "count": 12, "truncated": false }
}
```

* Without `from` or `to`, the period starts today and lasts 7 days. It is limited to 366 days.
* A list of bookings returns at most 2,000 items: if `meta.truncated` is `true`, reduce the period.
* When a booking is created, `meta.warnings` may contain warnings that do not prevent it from being saved.

## 4 - Errors

All errors have the same form, including unknown addresses (404):

```
{ "error": { "code": "invalid_period", "message": "« to » doit être postérieur à « from ».", "details": { ... } } }
```

`code` is stable and can be tested by the application; `message` is a readable text to display to the user (in French); `details` is optional.

| HTTP status | Default code | Case |
| :---------: | :-------------- | :-- |
| 400 | `bad_request` | Malformed request (`invalid_json`: body that is not a valid JSON object) |
| 401 | `unauthenticated` | Token missing, invalid or expired |
| 403 | `forbidden` | Insufficient rights |
| 404 | `not_found` | Item or address not found |
| 405 | `method_not_allowed` | HTTP method not supported by the route |
| 409 | `conflict` | Time slot already booked (`slot_unavailable`, the conflicting bookings are in `details.conflicts`) |
| 422 | `unprocessable` | Data refused (invalid period, maximum duration exceeded, mandatory field missing...) |
| 429 | `too_many_attempts` | Too many failed login attempts |
| 503 | `api_disabled`, `maintenance`, `busy` | API disabled, GRR under maintenance or server busy |

For 4xx errors, the `code` field is often more precise than the default code (for example `invalid_period`, `max_duration_exceeded`, `too_far_in_advance`).

## 5 - Creating a booking

```
curl -X POST https://www.mysite.com/grr/api/v1/entries \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "room_id": 4,
    "start": "2027-01-15T14:00:00+01:00",
    "end": "2027-01-15T15:30:00+01:00",
    "name": "Project update",
    "type": "A",
    "notify": true
  }'
```

The checks are the same as in the booking form: rights on the resource, conflicts, times and maximum duration of the area, mandatory fields. The fields are detailed on the [REST API](../../administration/systeme/application-interne/index.md) configuration page.

## 6 - Tips

* Store the token in the device's secure storage, never the password.
* Handle error 401 by asking the user for their login and password again.
* Use `GET /status` to check that the API is active before displaying the login screen.
* If GRR is installed in a subfolder (e.g. `/grr/`), the API responds at `/grr/api/v1/...`.
