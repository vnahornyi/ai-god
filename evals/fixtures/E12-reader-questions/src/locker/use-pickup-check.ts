// new
import { useState } from 'react';
import { refresh } from '../shared/load';
import type { Request } from '../shared/cache';
import { getCheckResult } from './get-check-result';
import type { LockerEvent, Parcel, ParcelResponse } from './locker.types';
import type { CheckResult, PickupAttempt } from './pickup-attempt.types';
import { useSendCompleted } from './use-send-completed';

const FIRST: PickupAttempt = { hasCompletedResult: false };

export function usePickupCheck(parcel: Parcel, request: Request<ParcelResponse>) {
  const [attempt, setAttempt] = useState(FIRST);
  const [check, setCheck] = useState<CheckResult>({ phase: 'show' });
  const sendCompleted = useSendCompleted();

  async function run(next: PickupAttempt) {
    setAttempt(next);
    const fresh = await refresh(request, { afterCurrent: true });
    if (!fresh.parcel) return setCheck({ phase: 'unconfirmed' });
    const result = getCheckResult(next, fresh.parcel, 1);
    if (result.phase === 'new-attempt') setAttempt(FIRST);
    setCheck(result);
    sendCompleted(next, fresh.parcel);
  }

  function handleLockerEvent(event: LockerEvent) {
    const until = parcel.pickupUntil ? Date.parse(parcel.pickupUntil) : null;
    void run({
      ...attempt,
      result: { inner: event.type, isPositive: event.type === 'closed' && event.sensor === 'ok' },
      hasCompletedResult: attempt.hasCompletedResult || event.type === 'closed',
      // The locker can time out before the time the server sent.
      expiredUntil: event.type === 'timeout' ? until : attempt.expiredUntil,
    });
  }

  function handleTimer() {
    const until = parcel.pickupUntil ? Date.parse(parcel.pickupUntil) : null;
    void run({ ...attempt, expiredUntil: until });
  }

  return { check, handleLockerEvent, handleTimer };
}
