import type { Parcel } from './locker.types';

/** What the pickup page shows below the parcel. */
export type PickupView = 'status' | 'extend-button' | 'locker-not-confirmed';

type Input = {
  /** The parcel as the server returned it after the last locker event or timer. */
  parcel: Parcel;
  isPickupTimeOver: boolean;
  hasLockerEvent: boolean;
};

export function getPickupView({ parcel, isPickupTimeOver, hasLockerEvent }: Input): PickupView {
  if (parcel.status === 'collected') return 'status';
  if (isPickupTimeOver) return parcel.canExtend ? 'extend-button' : 'status';
  return hasLockerEvent ? 'locker-not-confirmed' : 'status';
}
