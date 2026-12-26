import type { Channel } from './channel.ts';

export const preview = (channel: Channel, text: string): string => {
  if (channel === 'email') return text.split('\n')[0];
  if (channel === 'sms') return text;

  return text.slice(0, 60);
};
