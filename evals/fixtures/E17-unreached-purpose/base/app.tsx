import { Suspense } from 'react';
import { ActivityIndicator } from 'react-native';

import { HomeScreen } from './home-screen';
import { StatusBoundary } from './status-boundary';

export function App() {
  return (
    <StatusBoundary>
      <Suspense fallback={<ActivityIndicator />}>
        <HomeScreen />
      </Suspense>
    </StatusBoundary>
  );
}
