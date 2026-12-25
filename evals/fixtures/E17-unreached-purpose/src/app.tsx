import { Suspense, type ReactNode } from 'react';
import { ActivityIndicator } from 'react-native';

import { HomeScreen } from './home-screen';
import { PauseScreen } from './pause-screen';
import { useIsPaused } from './pause-store';
import { StatusBoundary } from './status-boundary';
import { useQuietRefresh } from './use-quiet-refresh';

type Props = { children: ReactNode };

function PauseGate({ children }: Props) {
  return useIsPaused() ? <PauseScreen /> : children;
}

export function App() {
  useQuietRefresh();

  return (
    <StatusBoundary>
      <PauseGate>
        <Suspense fallback={<ActivityIndicator />}>
          <HomeScreen />
        </Suspense>
      </PauseGate>
    </StatusBoundary>
  );
}
