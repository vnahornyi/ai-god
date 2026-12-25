import { useSyncExternalStore } from 'react';

let isPaused = false;
const listeners = new Set<() => void>();

function subscribe(listener: () => void) {
  listeners.add(listener);
  return () => {
    listeners.delete(listener);
  };
}

export function setPaused(value: boolean) {
  if (value === isPaused) return;

  isPaused = value;
  listeners.forEach(listener => listener());
}

export function useIsPaused(): boolean {
  return useSyncExternalStore(subscribe, () => isPaused);
}
