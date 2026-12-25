import { useSyncExternalStore } from 'react';

import { loadShopStatus, type ShopStatus } from './api';

let current: Promise<ShopStatus> | null = null;
const listeners = new Set<() => void>();

function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
  };
}

/** The promise of the shop status; the first reader starts the request. */
function getStatus(): Promise<ShopStatus> {
  current ??= loadShopStatus();
  return current;
}

export function useStatusPromise(): Promise<ShopStatus> {
  return useSyncExternalStore(subscribe, getStatus);
}
