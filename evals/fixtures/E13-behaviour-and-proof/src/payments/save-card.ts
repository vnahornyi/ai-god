import type { CardInput } from './card.types.ts';
import { submitCard } from './submit-card.ts';
import type { HttpClient } from '../vendor/tiny-http.ts';

/** Saves the card for later payments; the profile shows a tick when it resolves to true. */
export const saveCard = (client: HttpClient, card: CardInput): Promise<boolean> =>
  submitCard(client, card).then(
    () => true,
    () => false,
  );
