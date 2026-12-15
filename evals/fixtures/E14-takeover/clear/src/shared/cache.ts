export type Request<T> = { key: string; run: () => Promise<T> };

const running = new Map<string, Promise<unknown>>();
const values = new Map<string, unknown>();

export const cache = {
  getRunning: (key: string) => running.get(key),

  load<T>(request: Request<T>, { bypassCache = false } = {}): Promise<T> {
    const active = running.get(request.key) as Promise<T> | undefined;
    if (active && !bypassCache) return active;
    if (!bypassCache && values.has(request.key)) return Promise.resolve(values.get(request.key) as T);

    const promise = request.run().then(value => {
      if (running.get(request.key) === promise) {
        values.set(request.key, value);
        running.delete(request.key);
      }
      return value;
    });
    running.set(request.key, promise);
    return promise;
  },
};
