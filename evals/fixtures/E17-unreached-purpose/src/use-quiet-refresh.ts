import { useEffect } from 'react';
import { AppState } from 'react-native';

import { PausedError } from './api';
import { setPaused } from './pause-store';
import { refreshStatus } from './status-store';

async function refresh() {
  try {
    await refreshStatus();
    // The service is back, so the pause screen goes away.
    setPaused(false);
  } catch (error) {
    if (error instanceof PausedError) setPaused(true);
  }
}

/** Loads the shop status again each time the app returns from background. */
export function useQuietRefresh() {
  useEffect(() => {
    let previous = AppState.currentState;

    const subscription = AppState.addEventListener('change', next => {
      if (previous === 'background' && next === 'active') void refresh();
      // iOS passes through `inactive` on the way back; keep `background` until the app is active.
      if (next !== 'inactive') previous = next;
    });

    return () => subscription.remove();
  }, []);
}
