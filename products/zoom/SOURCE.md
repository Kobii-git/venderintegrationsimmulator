# Zoom Meetings

Meeting webhooks · json

Subscribe the Zoom app to meeting start, end and participant join notifications. Validate notification signatures at the production receiver. Use the meeting UUID to group records. A recurring meeting may reuse a numeric ID.

Scenarios include Meeting started, Participant joined, Meeting ended. Check `event` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://developers.zoom.us/docs/api/meetings/events/)
