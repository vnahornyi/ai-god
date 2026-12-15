// base
import { useContext } from 'react';
import { sessionContext } from './session-context';

/** Sign-in and sign-out happen only on /account. Both, in this tab or another, reload every tab. */
export function listenToAuth(channel: BroadcastChannel) {
  channel.onmessage = ({ data }) => {
    if (data.type === 'login' || data.type === 'logout') window.location.reload();
  };
}

export const useSession = () => useContext(sessionContext);
