export type ShopStatus = { shopName: string };

/** Thrown when the server answers that the service is paused. */
export class PausedError extends Error {}

export async function loadShopStatus(): Promise<ShopStatus> {
  const response = await fetch('https://shop.example/api/status');

  if (response.status === 503) throw new PausedError('paused');
  if (!response.ok) throw new Error(`status ${response.status}`);

  return response.json();
}
