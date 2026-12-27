# Box Enterprise Events

Enterprise events API v2 · json

Select the Box enterprise events stream for an authorized administrator. Retain the next stream position and de-duplicate by event ID. Map the source as a user for a login and as a file for a download.

Scenarios include Login successful, Login failed, File downloaded. Check `event_type` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://developer.box.com/reference/events-resources)
