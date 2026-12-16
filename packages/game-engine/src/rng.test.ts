import { describe, expect, it } from "vitest";
import type { RandomSource } from "./rng.js";

describe("RandomSource contract", () => {
  it("menerima sumber RNG deterministik tanpa bergantung pada browser atau jaringan", () => {
    const values = [0.1, 0.9];
    let cursor = 0;
    const deterministic: RandomSource = { next: () => values[cursor++] ?? 0 };

    expect(deterministic.next()).toBe(0.1);
    expect(deterministic.next()).toBe(0.9);
  });
});
