import { render, screen } from "@testing-library/react";
import { expect, it } from "vitest";
import { ProductOptions } from "../components/ProductOptions";
import type { ProductSummary } from "../types/api";
import { filterProducts } from "../utils/productSearch";

it("allows aliases and scenario search and retains custom modules", () => {
  const products = [
    { id: "aws-guardduty", display_name: "Amazon GuardDuty", description: "Cryptocurrency domain lookup" },
    { id: "bitdefender-gravityzone", display_name: "Bitdefender GravityZone" },
    { id: "trend-vision-one", display_name: "Trend Micro Vision One" },
    { id: "my-module", display_name: "Custom module" },
  ] as ProductSummary[];
  expect(filterProducts(products, " aws GUARD duty ")).toEqual([products[0]]);
  expect(filterProducts(products, "cryptocurrency")).toEqual([products[0]]);
  expect(filterProducts(products, "Antivirus EDR")).toEqual(products.slice(1, 3));
  render(<select><ProductOptions products={products} /></select>);
  expect(screen.getAllByRole("option")).toHaveLength(4);
  expect(screen.getByRole("group", { name: "Other sources" })).toHaveTextContent("Custom module");
});
