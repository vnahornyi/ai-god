import { getStores } from '../stores/get-stores.ts';
import type { Api } from '../stores/store.types.ts';

export async function getNearestStore(api: Api, city: string) {
  const stores = await getStores(api, city);
  const [nearest] = stores.sort((a, b) => (a.distance ?? Infinity) - (b.distance ?? Infinity));
  return nearest ?? null;
}
