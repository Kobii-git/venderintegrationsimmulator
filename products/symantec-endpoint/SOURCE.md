# Symantec Endpoint Protection

SEPM risk log excerpt · csv, cef

Enable external logging for risk events in Endpoint Protection Manager. Select a test group and compare the comma-separated Agent Risk Log values. This sample ends at the domain and omits optional trailing fields and the Syslog header.

Scenarios include Test file quarantined, Reputation risk deleted, Risk left unresolved. Check `ninth field (Actual action)` on the default wire sample.

Abbreviated CSV. JSON and CEF are simulator mappings. Compare the column order with your export.

- [Reference 1](https://knowledge.broadcom.com/external/article/155775/exporting-a-log-report-in-sepm-in-csv-fo.html)
- [Reference 2](https://www.elastic.co/docs/reference/integrations/symantec_endpoint)
