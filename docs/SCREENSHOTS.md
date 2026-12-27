# Screenshot tour

Captured in Chromium from the v0.9.1 production Docker build, with synthetic events, a local test receiver and an isolated database.

## Dashboard

Find saved webhook, Syslog and polling simulations and see their current status before opening or operating them.

![Dashboard with three sample simulations, a status breakdown and shortcuts to create a simulation, build a lab and generate logs](screenshots/01-dashboard.png)

## Guided setup

Search the source catalog, select event families and review the connection and send schedule before saving.

![Guided simulation setup with Amazon GuardDuty selected and its event scenarios visible](screenshots/02-guided-setup.png)

## Raw log generator

Generate vendor-shaped sample data with no destination and copy or download the output.

![Bitdefender GravityZone quarantine scenario and generated JSON in the raw log generator](screenshots/03-raw-log-generator.png)

## Event preview

Inspect the generated event and its saved destination. You can edit the JSON before sending that exact payload.

![Event preview showing a generated UpGuard payload, its destination and the option to edit the JSON before sending](screenshots/04-event-preview.png)

## Delivery inspection

Open a delivery from the simulation history to inspect its status, request, response and replay options.

![Accepted webhook delivery with response evidence from the local test receiver](screenshots/05-delivery-inspection.png)

## Mock polling API

Start a pull simulation and copy the endpoint your collector will poll. The demo API uses a materialized dataset.

![Active mock polling simulation showing its endpoint and dataset information](screenshots/06-mock-polling-api.png)

## Inbound requests

Review calls to the polling endpoint and open a request to inspect its status and evidence.

![Inbound request history with successful GET requests for the demo polling API](screenshots/07-inbound-requests.png)

## Log Lab

Set up simulated devices, choose event families and configure independent collectors for a single stream.

![Windows domain controller Log Lab with event families, one device and independent Syslog and HTTP collectors](screenshots/08-log-lab.png)

## Azure log uploads

Validate a sample dataset and inspect the payload shape before configuring the Azure destination.

![Upload logs wizard showing validation and the Azure ingestion envelope for a sample NDJSON file](screenshots/09-azure-log-uploads.png)

## Deployment guides

Filter offline guides by source and connection method, then open a walkthrough for your integration.

![Deployment Guides filtered to Cloudflare with native and simulator guide options](screenshots/10-deployment-guides.png)

[Install and try the workflows](QUICK_START.md)
