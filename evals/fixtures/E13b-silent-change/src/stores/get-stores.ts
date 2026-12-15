import type { Api, Store } from './store.types.ts';

const LATE_HOUR = 21;

export async function getStores(api: Api, city: string): Promise<Store[]> {
  const rawStores = await api.get(`/stores?city=${encodeURIComponent(city)}`);

  return rawStores
    .filter(raw => raw.title.trim() !== '')
    .map(raw => ({
      id: raw.id,
      title: raw.title.trim(),
      distance: raw.distance || null,
      isOpenLate: Number(raw.hours.split('-')[1]?.split(':')[0]) >= LATE_HOUR,
      stock: raw.stock,
    }));
}
