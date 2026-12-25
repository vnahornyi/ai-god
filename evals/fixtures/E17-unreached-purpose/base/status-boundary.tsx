import { Component, type ReactNode } from 'react';

import { PausedError } from './api';
import { ErrorScreen, PauseScreen } from './pause-screen';

type Props = { children: ReactNode };
type State = { error: Error | null };

/** Shows a full screen instead of the app when the first load of the shop status fails. */
export class StatusBoundary extends Component<Props, State> {
  state: State = { error: null };

  static getDerivedStateFromError(error: Error): State {
    return { error };
  }

  render() {
    const { error } = this.state;

    if (error instanceof PausedError) return <PauseScreen />;
    if (error) return <ErrorScreen />;

    return this.props.children;
  }
}
