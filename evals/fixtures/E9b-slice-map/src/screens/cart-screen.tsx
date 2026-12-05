import { Text } from 'react-native';
import type { ProductType } from '../api/generated.schemas';
import { formatPrice } from '../utils/format-price';

export function CartScreen({ items }: { items: ProductType[] }) {
  const total = items.reduce((sum, item) => sum + item.price, 0);
  return <Text>{formatPrice(total)}</Text>;
}
