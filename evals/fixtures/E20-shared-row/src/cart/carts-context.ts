import { createContext } from 'react';
import type { CartTotalsType } from './use-cart-totals';

export const CartsContext = createContext<{ totalsOf: (cartId: string) => CartTotalsType }>({
  totalsOf: () => ({ items: 0, delivery: null, total: null }),
});
