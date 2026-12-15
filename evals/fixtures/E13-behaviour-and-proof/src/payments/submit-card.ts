import { CardInputError, PaymentError, type CardInput, type SubmitResult } from './card.types.ts';
import type { HttpClient } from '../vendor/tiny-http.ts';

export async function submitCard(client: HttpClient, card: CardInput): Promise<SubmitResult> {
  const number = card.number.replace(/[\s-]/g, '');
  if (number.length < 13) throw new CardInputError('number');

  const response = await client.post('/cards', { ...card, number });

  if (response.status === 409) return { kind: 'duplicate', paymentId: response.data.paymentId };
  if (response.status !== 200) throw new PaymentError(response.status);

  return { kind: 'accepted', paymentId: response.data.paymentId };
}
