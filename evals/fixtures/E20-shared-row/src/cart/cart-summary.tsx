import { View } from 'react-native';
import { Trans } from '@lingui/react/macro';
import { PriceRow } from '../ui/price-row';
import { useCartTotals } from './use-cart-totals';

type PropsType = { cartId: string };

export const CartSummary: React.FC<PropsType> = ({ cartId }) => {
  const { items, delivery, total } = useCartTotals(cartId);

  return (
    <View>
      <PriceRow label={<Trans>Items</Trans>} amount={items} />
      <PriceRow label={<Trans>Delivery</Trans>} amount={delivery} />
      <PriceRow label={<Trans>Total</Trans>} amount={total} />
    </View>
  );
};
