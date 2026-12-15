// new
import type { LockerEvent } from './locker.types';

export type BoxResult = { inner: LockerEvent['type']; isPositive: boolean };

/** What happened in one attempt. */
export type PickupAttempt = {
  /** Set when time is up. */
  expiredUntil?: number | null;
  /** The latest reply. */
  result?: BoxResult;
  hasCompletedResult: boolean;
};

export type CheckResult = { phase: 'show' | 'unconfirmed' | 'can-extend' | 'new-attempt' };
