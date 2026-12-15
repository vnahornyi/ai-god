import { useState } from 'react';
import type { ParcelResponse } from './locker.types';

const LOCKER_SERVICE_DOWN = 503;

/** While the locker service is down, returns the last response that had this parcel. */
export function useLastParcel(response: ParcelResponse, parcelId: string): ParcelResponse {
  const [last, setLast] = useState<{ parcelId: string; response: ParcelResponse } | null>(null);
  const known = last?.parcelId === parcelId ? last.response : null;

  if (response.code === LOCKER_SERVICE_DOWN && known) return known;
  if (response.parcel && response !== known) setLast({ parcelId, response });

  return response;
}
