import { Platform } from 'react-native';
import { CartSummary } from './cart-summary';
import { CartSummaryTablet } from './cart-summary.tablet';

type PropsType = { route: { params: { cartId: string } } };

export const CartScreen: React.FC<PropsType> = ({ route }) => {
  const { cartId } = route.params;

  if (Platform.OS === 'ios' && Platform.isPad) return <CartSummaryTablet cartId={cartId} />;

  return <CartSummary cartId={cartId} />;
};
