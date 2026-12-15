import { getStores } from '../stores/get-stores.ts';
import type { Api } from '../stores/store.types.ts';

type ReserveApi = Api & { post: (path: string) => Promise<void> };

/** Reserves one item and returns how many are left in the store after that. */
export async function reserve(api: ReserveApi, city: string, storeId: string) {
  await api.post(`/stores/${storeId}/reserve`);
  const stores = await getStores(api, city);
  return stores.find(store => store.id === storeId)?.stock ?? 0;
}
