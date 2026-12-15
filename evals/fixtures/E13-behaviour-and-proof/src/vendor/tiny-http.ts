// tiny-http 2.1 — third-party, do not edit
export type HttpResponse = { status: number; data: Record<string, string> };
export type Transport = (path: string, body: object) => Promise<HttpResponse>;
export type ClientOptions = { logLevel: 'none' | 'basic' | 'body'; transport: Transport; log: (line: string) => void };
export type HttpClient = { post: (path: string, body: object) => Promise<HttpResponse> };

const describe = (path: string, response: HttpResponse) => `POST ${path} ${response.status}`;

export function createClient({ logLevel, transport, log }: ClientOptions): HttpClient {
  const failures = new Map<string, number>();

  return {
    async post(path, body) {
      const response = await transport(path, body);
      const failed = response.status >= 500 ? (failures.get(path) ?? 0) + 1 : 0;
      failures.set(path, failed);

      if (logLevel !== 'none') log(describe(path, response));
      if (logLevel === 'body' || (logLevel === 'basic' && failed > 1)) log(JSON.stringify(body));

      return response;
    },
  };
}
