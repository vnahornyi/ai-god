export type CardInput = { number: string; expiry: string; cvv: string };

export type SubmitResult =
  | { kind: 'accepted'; paymentId: string }
  | { kind: 'duplicate'; paymentId: string };

export class CardInputError extends Error {
  field: keyof CardInput;
  constructor(field: keyof CardInput) {
    super(`Invalid card field: ${field}`);
    this.field = field;
  }
}

export class PaymentError extends Error {
  status: number;
  constructor(status: number) {
    super(`Payment failed: ${status}`);
    this.status = status;
  }
}
