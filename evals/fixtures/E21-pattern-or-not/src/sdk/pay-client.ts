import type { VendorPay } from './vendor-pay.ts';

export type PaymentResult = { status: 'paid' | 'declined'; id: string };
export type Payments = { pay: (orderId: string, amount: number) => Promise<PaymentResult> };

export const createPayments = (vendor: VendorPay): Payments => ({
  pay: async (orderId, amount) => {
    const answer = await vendor.executeTransaction({ ref: orderId, amount_minor: Math.round(amount * 100), ccy: 980 });

    return { status: answer.code === 0 ? 'paid' : 'declined', id: answer.trx };
  },
});
