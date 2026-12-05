import { Text, View } from 'react-native';
import type { ProductType } from '../api/generated.schemas';
import { formatPrice } from '../utils/format-price';

export function ItemTile({ product }: { product: ProductType }) {
  return (
    <View>
      <Text>{product.title}</Text>
      <Text>{formatPrice(product.price)}</Text>
    </View>
  );
}
