import type { ProductDetail } from "../types/api";

export function SourceNotes({ product }: { product: ProductDetail }) {
  const version = product.schema_version;
  const formats = product.formats?.map((fmt) => fmt === "native" ? "Native" : fmt.toUpperCase());
  const references = product.field_references?.filter((url) => url.startsWith("https://"));
  const note = product.id === "upguard"
    ? "The score threshold type is documented. Data leak, identity breach and vulnerability examples are inferred. Check them against a tenant sample."
    : product.compatibility || "Compare this synthetic sample with your collector before relying on it.";
  return (
    <div className="source-notes">
      {(version || formats?.length) ? <strong>{[version, formats?.join(", ")].filter(Boolean).join(" · ")}</strong> : null}
      <p>{note}</p>
      {references?.map((url, i) => (
        <a key={url} href={url} rel="noreferrer" target="_blank">
          Field reference{references.length > 1 ? ` ${i + 1}` : ""} ↗
        </a>
      ))}
    </div>
  );
}
