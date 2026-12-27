# Proofpoint TAP

SIEM API v2 · json

Collect the TAP SIEM all-events response for bounded intervals. Expand the four arrays separately and retain the array name to distinguish blocked from permitted activity. Match messages and clicks by GUID.

Scenarios include Phishing message blocked, Phishing message delivered, Link click blocked. Check `populated event array` on the default wire sample.

Synthetic event for collector testing. The simulator sends the sample directly without a live service connection.

- [Reference 1](https://help.proofpoint.com/Threat_Insight_Dashboard/API_Documentation/SIEM_API)
