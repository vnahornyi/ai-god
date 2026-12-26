import { View } from 'react-native';
import { Trans } from '@lingui/react/macro';
import { PriceRow } from '../ui/price-row';

type PropsType = { order: { refunded: number; tax: number; paid: number } };

export const OrderTotals: React.FC<PropsType> = ({ order }) => (
  <View>
    <PriceRow label={<Trans>Refunded</Trans>} amount={order.refunded} />
    <PriceRow label={<Trans>Tax</Trans>} amount={order.tax} />
    <PriceRow label={<Trans>Paid</Trans>} amount={order.paid} />
  </View>
);
