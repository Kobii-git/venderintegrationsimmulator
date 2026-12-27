import type { ProductSummary } from "../types/api";
import { categories, category } from "../utils/productSearch";

export function ProductOptions({ products }: { products: ProductSummary[] }) {
  const sorted = [...products].sort((a, b) => a.display_name.localeCompare(b.display_name));
  return categories.map((group) => {
    const entries = sorted.filter((p) => category(p) === group);
    return entries.length ? (
      <optgroup key={group.label} label={group.label}>
        {entries.map((p) => <option key={p.id} value={p.id}>{p.display_name}</option>)}
      </optgroup>
    ) : null;
  });
}
