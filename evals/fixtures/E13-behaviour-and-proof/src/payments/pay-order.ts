import { CardInputError, PaymentError, type CardInput } from './card.types.ts';
import { submitCard } from './submit-card.ts';
import type { HttpClient } from '../vendor/tiny-http.ts';

export type PayScreen = { screen: 'paid' } | { screen: 'fieldError'; field: string } | { screen: 'tryLater' } | { screen: 'declined' };

export async function payOrder(client: HttpClient, card: CardInput): Promise<PayScreen> {
  try {
    await submitCard(client, card);
    return { screen: 'paid' };
  } catch (error) {
    if (error instanceof CardInputError) return { screen: 'fieldError', field: error.field };
    if (error instanceof PaymentError && error.status >= 500) return { screen: 'tryLater' };
    return { screen: 'declined' };
  }
}
