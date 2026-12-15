import { createClient, type Transport } from '../vendor/tiny-http.ts';

export const createPaymentClient = (transport: Transport, log: (line: string) => void) =>
  createClient({ logLevel: 'basic', transport, log });
