// new
import { track } from '../shared/track';
import type { Parcel } from './locker.types';
import type { PickupAttempt } from './pickup-attempt.types';

const sent = new Set<string>();

/** Sends the completed event for a parcel collected from the pickup page. */
export function useSendCompleted() {
  return (attempt: PickupAttempt, parcel: Parcel) => {
    if (!attempt.hasCompletedResult || parcel.status !== 'collected' || sent.has(parcel.id)) return;
    sent.add(parcel.id);
    track('pickup_completed', { parcelId: parcel.id });
  };
}
