import { getStores } from '../stores/get-stores.ts';
import type { Api } from '../stores/store.types.ts';

/** Titles for the list screen, in the order of the server. */
export async function getStoreTitles(api: Api, city: string) {
  const stores = await getStores(api, city);
  return stores.map(store => store.title);
}
