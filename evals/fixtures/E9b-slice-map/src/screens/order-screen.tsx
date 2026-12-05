import { Text } from 'react-native';
import type { ProductType } from '../api/generated.schemas';
import { formatPrice } from '../utils/format-price';

export function OrderScreen({ product, discount }: { product: ProductType; discount: number }) {
  return (
    <>
      <Text>{product.priceText}</Text>
      <Text>{formatPrice(discount)}</Text>
    </>
  );
}
