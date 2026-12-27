import type { ProductSummary } from "../types/api";

export const categories = [
  {
    label: "Endpoint protection & EDR",
    terms: "antivirus endpoint protection edr xdr",
    ids: [
      "bitdefender-gravityzone", "carbon-black-cloud", "cisco-secure-endpoint", "cortex-xdr",
      "crowdstrike", "defender-xdr", "eset-protect", "jamf-protect", "kaspersky-ksc",
      "sentinelone", "sophos-central", "symantec-endpoint", "trellix-epo", "trend-micro",
      "trend-vision-one", "windows-defender-av",
    ],
  },
  {
    label: "Amazon Web Services",
    terms: "aws amazon cloud",
    ids: ["aws-cloudtrail", "aws-guardduty", "aws-inspector", "aws-route53-resolver", "aws-security-hub", "aws-vpc-flow", "aws-waf"],
  },
  {
    label: "Cloud & infrastructure",
    terms: "cloud infrastructure",
    ids: ["azure-activity", "defender-cloud", "gcp-audit", "gcp-security-command-center", "kubernetes-audit", "vmware-esxi", "upguard"],
  },
  {
    label: "Identity & access",
    terms: "identity authentication access sso",
    ids: ["aruba-clearpass", "cisco-duo", "entra-id", "okta", "windows-dc"],
  },
  {
    label: "Email & business apps",
    terms: "apps saas",
    ids: ["box-events", "github-audit", "google-workspace", "jira-cloud", "microsoft-365", "mimecast", "proofpoint-tap", "salesforce", "slack-audit", "zoom"],
  },
  {
    label: "Network & security",
    terms: "network",
    ids: [
      "check-point", "cisco-asa", "cisco-ftd", "cisco-ios", "cisco-umbrella", "cloudflare",
      "f5-bigip", "fortinet", "infoblox", "juniper-srx", "netscaler", "palo-alto", "sonicwall",
      "sophos-firewall", "watchguard", "zscaler",
    ],
  },
  { label: "Operating systems", terms: "os system", ids: ["windows-sysmon", "linux"] },
  { label: "Demos & uploads", terms: "test", ids: ["demo-http", "demo-pull", "demo-syslog", "uploaded-logs"] },
  { label: "Other sources", terms: "", ids: [] },
];

const lookup = new Map(categories.flatMap((group) => group.ids.map((id) => [id, group] as const)));
const synonyms: Record<string, string> = {
  "aws-guardduty": "guard duty findings", "aws-route53-resolver": "route 53 dns",
  "aws-security-hub": "securityhub asff", "cisco-duo": "2fa two factor",
  "gcp-security-command-center": "google cloud scc", "kubernetes-audit": "k8s",
  "proofpoint-tap": "mail phishing", "trellix-epo": "epolicy orchestrator",
  "trend-vision-one": "visionone", "windows-defender-av": "windows defender av",
  "windows-dc": "active directory domain controller", "github-audit": "git hub",
};

export function category(product: ProductSummary) {
  return lookup.get(product.id) ?? categories[categories.length - 1];
}

export function filterProducts(products: ProductSummary[], search: string) {
  const words = search.trim().toLowerCase().split(/\s+/);
  return products.filter((p) => {
    const group = category(p);
    const text = [p.id, p.display_name, p.description, p.schema_version, p.formats?.join(" "),
      group.label, group.terms, synonyms[p.id]].join(" ").toLowerCase();
    return words.every((word) => text.includes(word));
  });
}
