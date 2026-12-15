// base
export function track(event: string, payload: Record<string, string>) {
  navigator.sendBeacon('/events', JSON.stringify({ event, ...payload }));
}
