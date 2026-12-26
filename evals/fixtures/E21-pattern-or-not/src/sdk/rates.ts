export type Rates = { rate: (currency: string) => Promise<number> };

export const cachedRates = (rates: Rates, ttlMs: number): Rates => {
  const kept = new Map<string, { value: Promise<number>; until: number }>();

  return {
    rate: (currency) => {
      const known = kept.get(currency);
      if (known && known.until > Date.now()) return known.value;

      const value = rates.rate(currency);
      kept.set(currency, { value, until: Date.now() + ttlMs });

      return value;
    },
  };
};
