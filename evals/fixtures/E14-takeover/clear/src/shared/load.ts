import { cache, type Request } from './cache';

/** Sends the request again. The result is never older than this call. */
export const refresh = <T>(request: Request<T>): Promise<T> => cache.load(request, { bypassCache: true });
