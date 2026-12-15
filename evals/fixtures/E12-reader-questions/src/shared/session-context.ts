// base
import { createContext } from 'react';
export const sessionContext = createContext<{ token: string | null }>({ token: null });
