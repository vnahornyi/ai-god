import { use } from 'react';
import { CartsContext } from './carts-context';

export type CartTotalsType = {
  items: number;
  // null until the courier service has answered for this address
  delivery: number | null;
  total: number | null;
};

export const useCartTotals = (cartId: string): CartTotalsType => use(CartsContext).totalsOf(cartId);
