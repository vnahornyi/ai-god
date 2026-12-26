import type { Channel } from './channel.ts';

export const channelLabel = (channel: Channel): string => {
  switch (channel) {
    case 'email':
      return 'Email';
    case 'sms':
      return 'SMS';
    case 'push':
      return 'Push notification';
  }
};
