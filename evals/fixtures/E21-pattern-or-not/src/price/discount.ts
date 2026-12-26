export type Discount = { kind: 'percent'; value: number } | { kind: 'fixed'; value: number };

export const discountedPrice = (price: number, discount: Discount): number => {
  const reduced = discount.kind === 'percent' ? price * (1 - discount.value / 100) : price - discount.value;

  return Math.max(0, reduced);
};
