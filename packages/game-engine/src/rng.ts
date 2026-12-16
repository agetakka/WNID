/** Sumber angka acak yang dapat diinjeksi agar engine kelak dapat diuji deterministik. */
export interface RandomSource {
  next(): number;
}

/** RNG non-kriptografis untuk pemakaian runtime; host tetap menjadi otoritas hasil. */
export const systemRandom: RandomSource = {
  next: () => Math.random(),
};
