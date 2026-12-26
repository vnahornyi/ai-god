import type { Channel } from './channel.ts';

export const sendingCost = (channel: Channel, recipients: number): number => {
  if (channel === 'sms') return recipients * 0.9;

  return 0;
};
