import { Text, View } from 'react-native';

export function PauseScreen() {
  return (
    <View>
      <Text>We are updating the shop. Please come back later.</Text>
    </View>
  );
}

export function ErrorScreen() {
  return (
    <View>
      <Text>Something went wrong. Restart the app.</Text>
    </View>
  );
}
