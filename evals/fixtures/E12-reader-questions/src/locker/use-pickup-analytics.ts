// new
import { useEffect } from 'react';
import { track } from '../shared/track';
import type { Parcel } from './locker.types';

/** Sends pickup_opened, and pickup_completed for parcels handed over by a courier. */
export function usePickupAnalytics(parcel: Parcel, isCourier: boolean) {
  // The page is opened once per visit; a courier parcel never produces a locker event.
  useEffect(() => {
    track('pickup_opened', { parcelId: parcel.id });
    if (isCourier && parcel.status === 'collected') track('pickup_completed', { parcelId: parcel.id });
  }, [isCourier, parcel.id, parcel.status]);
}
