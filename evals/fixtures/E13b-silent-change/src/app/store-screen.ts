import { getStores } from '../stores/get-stores.ts';
import type { Api, Store } from '../stores/store.types.ts';

export type StoreScreen = { state: 'ready'; stores: Store[] } | { state: 'error'; retry: () => Promise<StoreScreen> };

export async function openStoreScreen(api: Api, city: string): Promise<StoreScreen> {
  try {
    return { state: 'ready', stores: await getStores(api, city) };
  } catch {
    return { state: 'error', retry: () => openStoreScreen(api, city) };
  }
}
