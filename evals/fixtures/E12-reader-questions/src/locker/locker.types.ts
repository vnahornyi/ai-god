// base
export type LockerStatus = 'waiting' | 'opened' | 'collected' | 'expired';
export type Parcel = {
  id: string;
  lockerId: string;
  status: LockerStatus;
  /** ISO time, null when the locker service did not send one. */
  pickupUntil: string | null;
  canExtend: boolean;
};
export type ParcelResponse = { parcel: Parcel | null; code: number };
export type LockerEvent = { type: 'opened' | 'closed' | 'timeout'; sensor: 'ok' | 'fault' };
