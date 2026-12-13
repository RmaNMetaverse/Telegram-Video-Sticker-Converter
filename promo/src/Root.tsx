import {Composition} from 'remotion';
import {Promo, promoSchema} from './Promo';
import {PromoVertical} from './PromoVertical';

export const Root = () => {
  const defaultProps = {
    title: 'Turn Any Video Into Telegram Stickers',
    subtitle: 'VP9 · Transparent Alpha · Under 256 KB · 30 FPS',
    accentColor: '#38bdf8',
  };

  return (
    <>
      <Composition
        id="Promo"
        component={Promo}
        durationInFrames={540}
        fps={30}
        width={1920}
        height={1080}
        schema={promoSchema}
        defaultProps={defaultProps}
      />
      <Composition
        id="PromoVertical"
        component={PromoVertical}
        durationInFrames={540}
        fps={30}
        width={1080}
        height={1920}
        schema={promoSchema}
        defaultProps={defaultProps}
      />
    </>
  );
};
