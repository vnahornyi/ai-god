import { Text } from 'react-native';

export type IconNameType = 'close' | 'back' | 'share';

const GLYPHS: Record<IconNameType, string> = { close: '×', back: '‹', share: '↗' };

export const Icon: React.FC<{ name: IconNameType }> = ({ name }) => <Text>{GLYPHS[name]}</Text>;
