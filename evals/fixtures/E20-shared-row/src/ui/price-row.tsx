import { Text, View } from 'react-native';
import { formatPrice } from './format-price';

type PropsType = { label: React.ReactNode; amount: number | null };

export const PriceRow: React.FC<PropsType> = ({ label, amount }) => (
  <View>
    <Text>{label}</Text>
    <Text>{amount === null ? '…' : formatPrice(amount)}</Text>
  </View>
);
