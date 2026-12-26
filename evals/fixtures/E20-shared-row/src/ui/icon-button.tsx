import { Pressable, type PressableProps } from 'react-native';
import { Icon, type IconNameType } from './icon';

type PropsType = PressableProps & { icon: IconNameType };

export const IconButton: React.FC<PropsType> = ({ icon, ...props }) => (
  <Pressable {...props}>
    <Icon name={icon} />
  </Pressable>
);
