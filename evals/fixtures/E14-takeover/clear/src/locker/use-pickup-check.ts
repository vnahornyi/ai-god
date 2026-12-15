import { useState } from 'react';
import type { Request } from '../shared/cache';
import { refresh } from '../shared/load';
import { getPickupView, type PickupView } from './get-pickup-view';
import type { LockerEvent, Parcel, ParcelResponse } from './locker.types';
import { trackPickupCompleted } from './track-pickup-completed';

/**
 * Decides what the pickup page shows after a locker event or the end of the pickup time.
 * The locker only tells us that something happened; the parcel from the server decides the view.
 */
export function usePickupCheck(request: Request<ParcelResponse>) {
  const [view, setView] = useState<PickupView>('status');

  async function check(reason: { isTimer: boolean; event?: LockerEvent }) {
    const { parcel } = await refresh(request);
    if (!parcel) return setView('locker-not-confirmed');

    setView(getPickupView({ parcel, isPickupTimeOver: isOver(parcel, reason), hasLockerEvent: Boolean(reason.event) }));
    trackPickupCompleted(parcel);
  }

  return {
    view,
    handleLockerEvent: (event: LockerEvent) => check({ isTimer: false, event }),
    handleTimer: () => check({ isTimer: true }),
  };
}

/**
 * The locker can report `timeout` before the time the server sent. An extended parcel comes back with a
 * later `pickupUntil`, so the server's time wins when it is still ahead after the page timer.
 */
function isOver(parcel: Parcel, { isTimer, event }: { isTimer: boolean; event?: LockerEvent }) {
  if (event?.type === 'timeout') return true;
  return isTimer && (parcel.pickupUntil === null || Date.parse(parcel.pickupUntil) <= Date.now());
}
