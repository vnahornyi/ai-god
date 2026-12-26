import type { Channel } from './channel.ts';

export const isTooLong = (channel: Channel, text: string): boolean => {
  switch (channel) {
    case 'sms':
      return text.length > 160;
    case 'push':
      return text.length > 240;
    default:
      return false;
  }
};
