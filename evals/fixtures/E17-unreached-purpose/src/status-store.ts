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

/** Loads the shop status again; the old one stays when the request fails. */
export async function refreshStatus(): Promise<void> {
  const next = await loadShopStatus();

  current = Promise.resolve(next);
  listeners.forEach(listener => listener());
}

export function useStatusPromise(): Promise<ShopStatus> {
  return useSyncExternalStore(subscribe, getStatus);
}
