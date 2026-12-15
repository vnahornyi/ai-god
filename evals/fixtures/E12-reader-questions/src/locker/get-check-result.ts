// new
import { canOpenNewBox } from './can-open-new-box';
import type { Parcel } from './locker.types';
import type { CheckResult, PickupAttempt } from './pickup-attempt.types';

/** Gets the check result. */
export function getCheckResult(attempt: PickupAttempt, parcel: Parcel, maxExtensions: number): CheckResult {
  if (parcel.status === 'collected') return { phase: 'show' };
  if (attempt.expiredUntil !== undefined) {
    if (canOpenNewBox(attempt.expiredUntil, parcel, maxExtensions)) return { phase: 'new-attempt' };
    return { phase: parcel.canExtend ? 'can-extend' : 'show' };
  }
  return { phase: attempt.result ? 'unconfirmed' : 'show' };
}
