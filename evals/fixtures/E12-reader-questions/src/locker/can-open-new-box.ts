// new
import type { Parcel } from './locker.types';

/**
 * Checks that the server has opened the box again.
 */
export function canOpenNewBox(expiredUntil: number | null, parcel: Parcel, maxExtensions: number) {
  if (maxExtensions < 1 || parcel.pickupUntil === null) return false;
  const until = Date.parse(parcel.pickupUntil);
  return until > Date.now() && until !== expiredUntil;
}
