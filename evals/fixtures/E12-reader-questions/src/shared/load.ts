// changed
import { cache, type Request } from './cache';

/** Runs the request again and returns its result. */
export async function refresh<T>(
  request: Request<T>,
  { afterCurrent = false }: { afterCurrent?: boolean } = {}, // +
): Promise<T> {
  if (afterCurrent) await cache.getRunning(request.key); // +
  return cache.load(request, { bypassCache: true });
}
