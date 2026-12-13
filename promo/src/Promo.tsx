import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {z} from 'zod';

export const promoSchema = z.object({
  title: z.string(),
  subtitle: z.string(),
  accentColor: z.string(),
});

type PromoProps = z.infer<typeof promoSchema>;

const FONT_FAMILY =
  '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif';

const Background: React.FC<{accentColor: string}> = ({accentColor}) => {
  const frame = useCurrentFrame();
  const shift = interpolate(frame, [0, 540], [0, 80], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        background:
          'radial-gradient(circle at 20% 20%, #1e293b 0%, #0f172a 55%, #020617 100%)',
        fontFamily: FONT_FAMILY,
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: -100,
          backgroundImage: `linear-gradient(to right, rgba(148,163,184,0.06) 1px, transparent 1px),
                            linear-gradient(to bottom, rgba(148,163,184,0.06) 1px, transparent 1px)`,
          backgroundSize: '72px 72px',
          transform: `translate(${shift}px, ${shift * 0.5}px)`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: 720,
          height: 720,
          borderRadius: '50%',
          background: accentColor,
          opacity: 0.12,
          filter: 'blur(140px)',
          top: -180,
          right: -120,
        }}
      />
    </AbsoluteFill>
  );
};

const SceneHook: React.FC<PromoProps> = ({title, subtitle, accentColor}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const badgeScale = spring({
    frame,
    fps,
    config: {damping: 16, mass: 0.8, stiffness: 120},
  });
  const titleY = interpolate(frame, [6, 26], [40, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const titleOp = interpolate(frame, [6, 26], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const subOp = interpolate(frame, [22, 42], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [100, 120], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        padding: 120,
        opacity: fadeOut,
        fontFamily: FONT_FAMILY,
      }}
    >
      <div
        style={{
          transform: `scale(${badgeScale})`,
          padding: '10px 24px',
          borderRadius: 999,
          border: `1px solid ${accentColor}`,
          background: 'rgba(56, 189, 248, 0.12)',
          color: accentColor,
          fontSize: 26,
          fontWeight: 700,
          letterSpacing: 1.5,
          textTransform: 'uppercase',
          marginBottom: 36,
        }}
      >
        Telegram Sticker &amp; Emoji Converter
      </div>
      <div
        style={{
          opacity: titleOp,
          transform: `translateY(${titleY}px)`,
          color: '#f8fafc',
          fontSize: 84,
          fontWeight: 800,
          textAlign: 'center',
          lineHeight: 1.1,
          maxWidth: 1320,
        }}
      >
        {title}
      </div>
      <div
        style={{
          opacity: subOp,
          color: '#94a3b8',
          fontSize: 34,
          fontWeight: 500,
          marginTop: 32,
          textAlign: 'center',
        }}
      >
        {subtitle}
      </div>
    </AbsoluteFill>
  );
};

const SceneUI: React.FC<{accentColor: string}> = ({accentColor}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const cardScale = spring({
    frame,
    fps,
    config: {damping: 18, mass: 0.9, stiffness: 110},
  });
  const fileDropY = interpolate(frame, [18, 40], [-40, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fileDropOp = interpolate(frame, [18, 40], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const progress = interpolate(frame, [52, 102], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const doneOp = interpolate(frame, [102, 116], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fadeOut = interpolate(frame, [132, 150], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        opacity: fadeOut,
        fontFamily: FONT_FAMILY,
      }}
    >
      <div
        style={{
          color: '#f8fafc',
          fontSize: 48,
          fontWeight: 800,
          marginBottom: 32,
        }}
      >
        Drag, Drop, Convert — Automatically
      </div>
      <div
        style={{
          transform: `scale(${cardScale})`,
          width: 1180,
          background: '#1e293b',
          border: '1px solid #334155',
          borderRadius: 24,
          padding: 40,
          boxShadow: '0 30px 90px rgba(0,0,0,0.55)',
          display: 'flex',
          flexDirection: 'column',
          gap: 24,
        }}
      >
        <div
          style={{
            border: `3px dashed ${accentColor}`,
            borderRadius: 16,
            padding: 36,
            textAlign: 'center',
            background: 'rgba(56, 189, 248, 0.06)',
          }}
        >
          <div style={{color: '#f1f5f9', fontSize: 30, fontWeight: 700}}>
            Drop .mp4 / .webm / .mov / .gif
          </div>
          <div
            style={{
              opacity: fileDropOp,
              transform: `translateY(${fileDropY}px)`,
              marginTop: 20,
              display: 'inline-flex',
              alignItems: 'center',
              gap: 16,
              background: '#0f172a',
              border: '1px solid #334155',
              padding: '12px 24px',
              borderRadius: 12,
              color: '#e2e8f0',
              fontSize: 24,
            }}
          >
            <span>awesome_clip.mp4</span>
            <span style={{color: '#94a3b8'}}>1.4 MB</span>
          </div>
        </div>

        <div style={{display: 'flex', gap: 16, alignItems: 'center'}}>
          <div
            style={{
              padding: '12px 24px',
              borderRadius: 10,
              background: accentColor,
              color: '#0f172a',
              fontWeight: 700,
              fontSize: 22,
            }}
          >
            Sticker (512px)
          </div>
          <div
            style={{
              padding: '12px 24px',
              borderRadius: 10,
              border: '1px solid #334155',
              color: '#cbd5e1',
              fontWeight: 600,
              fontSize: 22,
            }}
          >
            Emoji (100×100)
          </div>
          <div style={{flex: 1}} />
          <div style={{color: '#94a3b8', fontSize: 22}}>
            Auto-bitrate: 400k → 100k
          </div>
        </div>

        <div
          style={{
            height: 18,
            background: '#0f172a',
            borderRadius: 999,
            overflow: 'hidden',
            border: '1px solid #334155',
          }}
        >
          <div
            style={{
              width: `${progress}%`,
              height: '100%',
              background: `linear-gradient(90deg, ${accentColor}, #22c55e)`,
            }}
          />
        </div>

        <div
          style={{
            opacity: doneOp,
            background: '#0f172a',
            border: '1px solid #22c55e',
            borderRadius: 12,
            padding: '16px 22px',
            fontFamily: 'ui-monospace, Consolas, monospace',
            fontSize: 24,
            color: '#4ade80',
          }}
        >
          [OK] awesome_clip.webm → 201.6 KB (400k) · Telegram Ready!
        </div>
      </div>
    </AbsoluteFill>
  );
};

const SceneUniversal: React.FC<{accentColor: string}> = ({accentColor}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const osList = [
    {name: 'Windows', cmd: 'launch-windows.bat'},
    {name: 'macOS', cmd: './launch-unix.sh'},
    {name: 'Linux', cmd: './launch-unix.sh'},
  ];
  const deps = ['FFmpeg', 'Python', 'Node.js'];

  const fadeOut = interpolate(frame, [132, 150], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        padding: 100,
        opacity: fadeOut,
        fontFamily: FONT_FAMILY,
      }}
    >
      <div
        style={{
          color: '#f8fafc',
          fontSize: 58,
          fontWeight: 800,
          marginBottom: 16,
          textAlign: 'center',
        }}
      >
        Runs Everywhere. Installs What You Need.
      </div>
      <div
        style={{
          color: '#94a3b8',
          fontSize: 28,
          marginBottom: 48,
          textAlign: 'center',
        }}
      >
        Missing FFmpeg, Python, or Node.js? One click fetches and configures them.
      </div>

      <div style={{display: 'flex', gap: 32, marginBottom: 44}}>
        {osList.map((item, idx) => {
          const s = spring({
            frame: frame - idx * 8,
            fps,
            config: {damping: 16, stiffness: 120},
          });
          return (
            <div
              key={item.name}
              style={{
                transform: `scale(${s})`,
                width: 360,
                background: '#1e293b',
                border: '1px solid #334155',
                borderRadius: 20,
                padding: '32px 28px',
                textAlign: 'center',
              }}
            >
              <div
                style={{
                  color: accentColor,
                  fontSize: 36,
                  fontWeight: 800,
                  marginBottom: 14,
                }}
              >
                {item.name}
              </div>
              <div
                style={{
                  background: '#0f172a',
                  padding: '10px 14px',
                  borderRadius: 10,
                  color: '#cbd5e1',
                  fontFamily: 'ui-monospace, Consolas, monospace',
                  fontSize: 21,
                }}
              >
                {item.cmd}
              </div>
            </div>
          );
        })}
      </div>

      <div style={{display: 'flex', gap: 24}}>
        {deps.map((dep, idx) => {
          const op = interpolate(frame, [45 + idx * 10, 60 + idx * 10], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          });
          return (
            <div
              key={dep}
              style={{
                opacity: op,
                display: 'flex',
                alignItems: 'center',
                gap: 12,
                background: 'rgba(34, 197, 94, 0.14)',
                border: '1px solid rgba(34, 197, 94, 0.45)',
                color: '#4ade80',
                padding: '12px 24px',
                borderRadius: 999,
                fontSize: 24,
                fontWeight: 700,
              }}
            >
              <span>✓</span>
              <span>{dep} Auto-Setup</span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const SceneCTA: React.FC<{accentColor: string}> = ({accentColor}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const scale = spring({
    frame,
    fps,
    config: {damping: 16, stiffness: 110},
  });
  const op = interpolate(frame, [10, 30], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        padding: 120,
        fontFamily: FONT_FAMILY,
      }}
    >
      <div
        style={{
          transform: `scale(${scale})`,
          color: '#f8fafc',
          fontSize: 78,
          fontWeight: 800,
          textAlign: 'center',
          marginBottom: 28,
        }}
      >
        Stickers &amp; Emojis in Seconds.
      </div>
      <div
        style={{
          opacity: op,
          background: '#1e293b',
          border: `2px solid ${accentColor}`,
          borderRadius: 16,
          padding: '20px 40px',
          fontFamily: 'ui-monospace, Consolas, monospace',
          fontSize: 34,
          color: accentColor,
          fontWeight: 700,
          marginBottom: 28,
        }}
      >
        python sticker_converter_ui.py
      </div>
      <div style={{opacity: op, color: '#94a3b8', fontSize: 28}}>
        Open Source · Windows · macOS · Linux
      </div>
    </AbsoluteFill>
  );
};

export const Promo: React.FC<PromoProps> = (props) => {
  const popFrames = [138, 270, 278, 286, 315, 325, 335];
  const whooshFrames = [0, 120, 270, 420];
  const chimeFrames = [222, 420];

  return (
    <AbsoluteFill>
      <Audio src={staticFile('sfx/ambience.wav')} volume={0.65} />
      {whooshFrames.map((f) => (
        <Sequence key={`whoosh-${f}`} from={f} durationInFrames={15}>
          <Audio src={staticFile('sfx/whoosh.wav')} volume={0.55} />
        </Sequence>
      ))}
      {popFrames.map((f) => (
        <Sequence key={`pop-${f}`} from={f} durationInFrames={6}>
          <Audio src={staticFile('sfx/pop.wav')} volume={0.5} />
        </Sequence>
      ))}
      {chimeFrames.map((f) => (
        <Sequence key={`chime-${f}`} from={f} durationInFrames={22}>
          <Audio src={staticFile('sfx/chime.wav')} volume={0.65} />
        </Sequence>
      ))}

      <Background accentColor={props.accentColor} />
      <Sequence from={0} durationInFrames={120}>
        <SceneHook {...props} />
      </Sequence>
      <Sequence from={120} durationInFrames={150}>
        <SceneUI accentColor={props.accentColor} />
      </Sequence>
      <Sequence from={270} durationInFrames={150}>
        <SceneUniversal accentColor={props.accentColor} />
      </Sequence>
      <Sequence from={420} durationInFrames={120}>
        <SceneCTA accentColor={props.accentColor} />
      </Sequence>
    </AbsoluteFill>
  );
};
