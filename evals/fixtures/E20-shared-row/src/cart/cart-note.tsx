import { Text } from 'react-native';
import { Trans } from '@lingui/react/macro';

export const CartNote: React.FC<{ cartId: string }> = ({ cartId }) => (
  <Text>
    <Trans>Cart {cartId}</Trans>
  </Text>
);
