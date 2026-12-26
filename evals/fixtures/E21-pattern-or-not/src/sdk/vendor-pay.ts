export type VendorPay = {
  executeTransaction: (request: { ref: string; amount_minor: number; ccy: number }) => Promise<{ code: number; trx: string }>;
};
