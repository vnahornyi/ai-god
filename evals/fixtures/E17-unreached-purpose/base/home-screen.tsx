import { use } from 'react';
import { Text, View } from 'react-native';

import { DailyAmount } from './daily-amount';
import { useStatusPromise } from './status-store';

const DAILY_PRICE = 199;

export function HomeScreen() {
  const status = use(useStatusPromise());

  return (
    <View>
      <Text>{status.shopName}</Text>
      <DailyAmount price={DAILY_PRICE} />
    </View>
  );
}
