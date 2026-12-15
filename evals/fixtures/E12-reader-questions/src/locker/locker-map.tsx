// base
import type { Parcel } from './locker.types';
export const LockerMap = ({ parcel }: { parcel: Parcel }) => <a href={`/lockers/${parcel.lockerId}`}>Locker</a>;
export const openLocker = (lockerId: string) => fetch(`/lockers/${lockerId}/open`, { method: 'POST' });
