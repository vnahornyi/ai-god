// new
import { useState } from 'react';
import { useSession } from '../shared/session';
import type { ParcelResponse } from './locker.types';

/** Keeps the last box status if the service is down for a short time. */
export function useLastParcel(response: ParcelResponse, parcelKey: string) {
  const { token } = useSession();
  const [last, setLast] = useState<{ key: string; token: string | null; response: ParcelResponse } | null>(null);

  const previous = last?.key === parcelKey && last.token === token ? last : null;

  if (response.code === 503 && previous) return previous.response;
  if (response.parcel && response !== previous?.response) setLast({ key: parcelKey, token, response });

  return response;
}
