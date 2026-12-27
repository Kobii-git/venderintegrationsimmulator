# First-run walkthroughs

[Install the simulator](INSTALLATION.md) and open [http://localhost:8080](http://localhost:8080). Start with a synthetic sample, then choose the workflow that matches how your collector receives data.

## Generate a sample

1. Open **Generate raw log**. Search for **Bitdefender** and select **Bitdefender GravityZone**.
2. Choose **Malware quarantined**, keep **Vendor payload**, and select **Generate raw log**.
3. Copy the result into a parser test or download it as a fixture. The output contains the raw body and the action sends no network traffic to a collector.

[Raw log generator screenshot](SCREENSHOTS.md#raw-log-generator)

## Send one webhook event

1. Open **New simulation**. Name it **Webhook smoke test**, select **Demo HTTP Product**, and select one scenario.
2. Continue to **Connection** and enter a test webhook URL that the container can reach. Choose the authentication settings your receiver expects.
3. Continue to **Schedule & behavior** and choose **Manual**. Review and create the simulation.
4. In **Tools & configuration**, open **Preview event** to inspect the generated sample. Return to the simulation and select **Send one now**. Inspect the result under **Deliveries**.

Use a receiver you control. A URL with `localhost` as its hostname points back to the simulator container. Use the receiver's DNS name on a shared Docker network if both services run in containers.

[Guided setup screenshot](SCREENSHOTS.md#guided-setup) · [Delivery inspection screenshot](SCREENSHOTS.md#delivery-inspection) · [Troubleshooting](TROUBLESHOOTING.md)

## Poll a mock API

1. Open **New simulation**, select **Demo Pull API Product** and choose its **Security Event** scenario.
2. For this local walkthrough, keep inbound authentication set to **None**, then create and start the simulation.
3. Copy the URL shown in the **Connection** tab and request it from the Docker host or enter it in a collector that can reach the simulator.
4. Open **Inbound Requests** to see the recorded request and inspect its details.

[Mock polling API screenshot](SCREENSHOTS.md#mock-polling-api) · [Inbound API details](INBOUND_MOCK_API.md) · [Protected remote access](PUBLIC_EXPOSURE.md)

## Test a Syslog or Azure pipeline

Open **Log Lab** to configure collectors, devices and delivery behavior. Open **Upload logs** for a one-off upload with record validation and a payload preview before sending. For an Azure test, use a workspace and DCR you control and check the target table after API acceptance.

[Log Lab operator guide](LOG_LAB.md) · [Azure Function relay](../azure/function-relay/README.md) · [Sentinel verification](SENTINEL_SMOKE_TEST.md)
