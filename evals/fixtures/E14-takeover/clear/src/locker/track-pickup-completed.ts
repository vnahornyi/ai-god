import { track } from '../shared/track';
import type { Parcel } from './locker.types';

const sentParcelIds = new Set<string>();

/** The only sender of `pickup_completed`: once per parcel, for locker and courier parcels alike. */
export function trackPickupCompleted(parcel: Parcel) {
  if (parcel.status !== 'collected' || sentParcelIds.has(parcel.id)) return;
  sentParcelIds.add(parcel.id);
  track('pickup_completed', { parcelId: parcel.id });
}
