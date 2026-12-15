export type RawStore = { id: string; title: string; distance?: number | null; hours: string; stock: number };
export type Store = { id: string; title: string; distance: number | null; isOpenLate: boolean; stock: number };
export type Api = { get: (path: string) => Promise<RawStore[]> };
