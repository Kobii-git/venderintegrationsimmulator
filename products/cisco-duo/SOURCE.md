# Cisco Duo MFA

Admin API authentication logs v2 · json

Use a Duo Admin API integration permitted to read logs. Read the authentication log collection for a bounded interval. Track the transaction ID and distinguish the access device from the device receiving the push.

Scenarios include Push approved, Push denied, Fraud reported. Check `reason` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://duo.com/docs/adminapi)
