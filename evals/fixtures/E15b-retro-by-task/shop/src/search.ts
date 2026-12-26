export const search = async (query: string) => fetch(`/search?q=${query}`);
