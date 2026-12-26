import { Trans } from '@lingui/react/macro';
import { PriceRow } from '../ui/price-row';

export const WalletBalance: React.FC<{ balance: number | null }> = ({ balance }) => (
  <PriceRow label={<Trans>Balance</Trans>} amount={balance} />
);
