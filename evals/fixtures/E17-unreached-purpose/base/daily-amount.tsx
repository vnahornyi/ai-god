import { Text } from 'react-native';

type Props = { price: number };

export function DailyAmount({ price }: Props) {
  return <Text>{price.toFixed(2)}</Text>;
}
