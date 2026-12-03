import React from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import edit from '../edit.json';

// Lauren's look: a storybook page. Fonts are installed system fonts (Caladea, Inter, JetBrains Mono); other machines fall back to serif/sans/mono.
const SERIF = 'Caladea, "DejaVu Serif", serif';
const SANS = 'Inter, "DejaVu Sans", sans-serif';
const MONO = '"JetBrains Mono", "DejaVu Sans Mono", monospace';
const INK = '#1d1b18', PAPER = '#f4efe4', GOLD = '#f4d58d', PUR = '#e8833a', MER = '#5b9bd5';
type Shot = {at: number; kind: string; name?: string; src?: number; scene?: string; zoom?: number; framed?: boolean};
const FPS = edit.fps, LEN = Math.round(edit.length * FPS), f = (s: number) => Math.round(s * FPS);
const shots = edit.shots as Shot[];
const ease = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};

const Clip: React.FC<{s: Shot; dur: number}> = ({s, dur}) => {
  const frame = useCurrentFrame();
  const drift = interpolate(frame, [0, dur], [1, 1.04]);
  const o = interpolate(frame, [0, 8], [0, 1], ease);
  const src = staticFile(`clips/${s.name}.mp4`);
  if (s.framed) {
    return (
      <AbsoluteFill style={{background: PAPER, opacity: o}}>
        <div style={{position: 'absolute', left: 240, top: 70, width: 1440, height: 810, borderRadius: 14, overflow: 'hidden', border: `6px solid ${INK}`, boxShadow: '0 24px 60px rgba(0,0,0,0.35)'}}>
          <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', transform: `scale(${drift})`}} />
        </div>
        <Tag />
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{opacity: o, overflow: 'hidden', background: '#000'}}>
      <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${(s.zoom ?? 1.12) * drift})`, transformOrigin: '50% 40%'}} />
      <Tag />
    </AbsoluteFill>
  );
};

const Tag: React.FC = () => (
  <div style={{position: 'absolute', right: 36, top: 30, fontFamily: SANS, fontSize: 22, fontWeight: 600, color: PAPER, background: 'rgba(29,27,24,0.8)', padding: '6px 14px', borderRadius: 6}}>
    Real gameplay · Lauren's playtest recording
  </div>
);

const MapCard: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, dur * 0.8], [1.45, 0.94], {...ease, easing: Easing.inOut(Easing.cubic)});
  const x = interpolate(frame, [0, dur * 0.8], [470, 0], {...ease, easing: Easing.inOut(Easing.cubic)});
  const o = interpolate(frame, [0, 10], [0, 1], ease);
  return (
    <AbsoluteFill style={{background: PAPER, opacity: o, alignItems: 'center', justifyContent: 'center'}}>
      <Img src={staticFile('story-flow.png')} style={{width: 1600, marginTop: -30, transform: `translateX(${x}px) scale(${scale})`, borderRadius: 10, boxShadow: '0 20px 50px rgba(0,0,0,0.25)'}} />
    </AbsoluteFill>
  );
};

const CODE: [string, string?][] = [
  ['# datapacks/generators/dialogue/lines_brindle.py', 'c'],
  ['def tobin():'],
  ["    n = NPC('tobin')"],
  ['    ...'],
  ["    n.page('dawn', 'After the night',"],
  ["           \"We're still breathing, @initiator. That's more than some can say. I'll not forget that night. Look at them, \"", 's'],
  ["           \"setting up camp across my bridge like it's market day. Hear them both out before you pick. Then get \"", 's'],
  ["           \"yourself to Highcrest: your trainer's waiting. I ride for the castle today. The Queen needs to hear what \"", 's'],
  ["           \"happened here.\",", 's'],
  ["           [B('Which side should I choose?', 'which'), B('Safe travels, Tobin.')], note='Lauren, after dawn.')", 'b'],
];

const CodeCard: React.FC = () => {
  const frame = useCurrentFrame();
  const hi = interpolate(frame, [40, 60], [0, 1], ease);
  const btn = interpolate(frame, [120, 140], [0, 1], ease);
  return (
    <AbsoluteFill style={{background: PAPER, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 1760, background: '#1f1d1a', borderRadius: 14, padding: '34px 40px', boxShadow: '0 24px 60px rgba(0,0,0,0.35)', fontFamily: MONO, fontSize: 23, lineHeight: 1.75, color: '#e9e2d2'}}>
        {CODE.map(([t, k], i) => (
          <div key={i} style={{whiteSpace: 'pre', color: k === 'c' ? '#8f8778' : undefined,
            background: k === 's' ? `rgba(244,213,141,${0.22 * hi})` : k === 'b' ? `rgba(91,155,213,${0.25 * btn})` : undefined,
            borderLeft: k === 's' ? `5px solid rgba(244,213,141,${hi})` : k === 'b' ? `5px solid rgba(91,155,213,${btn})` : '5px solid transparent', paddingLeft: 12}}>{t}</div>
        ))}
      </div>
      <div style={{position: 'absolute', top: 96, display: 'flex', gap: 24, fontFamily: SANS, fontSize: 26, fontWeight: 600}}>
        <span style={{opacity: hi, background: GOLD, color: INK, padding: '6px 16px', borderRadius: 6}}>Edit: the words in quotes</span>
        <span style={{opacity: btn, background: MER, color: '#fff', padding: '6px 16px', borderRadius: 6}}>Keep: page names, buttons, @initiator</span>
      </div>
    </AbsoluteFill>
  );
};

const TERM = [
  ['$ ', 'python3 datapacks/generators/dialogue/build.py', 0],
  ['', 'built /home/user/RPG-Minecraft/datapacks/rpg_story/data/rpg/function/', 30],
  ['$ ', 'grep -n "still breathing" docs/dialogue.md', 60],
  ['', "191:  > We're still breathing, @initiator. That's more than some can say. I'll not forget that night.", 90],
  ['', "221:  > We're still breathing, @initiator. That's more than some can say. I'll not forget that night. Look at them, sett…", 96],
] as const;

const TermCard: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: PAPER, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{width: 1760, minHeight: 420, background: '#121110', borderRadius: 14, padding: '30px 40px', boxShadow: '0 24px 60px rgba(0,0,0,0.35)', fontFamily: MONO, fontSize: 25, lineHeight: 1.8, color: '#d8d2c4'}}>
        {TERM.map(([p, t, at], i) => {
          const chars = p ? Math.floor(interpolate(frame, [at, at + 22], [0, t.length], ease)) : (frame >= at ? t.length : 0);
          return frame >= at ? <div key={i} style={{whiteSpace: 'pre'}}><span style={{color: '#9bd17f'}}>{p}</span><span style={{color: p ? '#fff' : '#cfc6b3'}}>{t.slice(0, chars)}</span></div> : null;
        })}
      </div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  const rise = (d: number) => ({opacity: interpolate(frame, [d, d + 14], [0, 1], ease), transform: `translateY(${interpolate(frame, [d, d + 14], [20, 0], ease)}px)`});
  return (
    <AbsoluteFill style={{background: INK, alignItems: 'center', justifyContent: 'center', textAlign: 'center', color: PAPER}}>
      <div style={{...rise(0), fontFamily: SERIF, fontSize: 96, fontWeight: 700}}>The Grey Plague</div>
      <div style={{...rise(8), fontFamily: SERIF, fontSize: 46, color: GOLD, marginTop: 10}}>A handoff for the next story writer</div>
      <div style={{...rise(16), fontFamily: SANS, fontSize: 32, marginTop: 34}}>Find the line · change the words · rebuild · check it in game</div>
      <div style={{...rise(26), position: 'absolute', bottom: 60, fontFamily: SANS, fontSize: 22, color: '#c9c0ad', lineHeight: 1.6}}>
        By Lauren · Gameplay: Lauren's playtest recording, Dec 2026 · Map: Falcon's Rock by Studio-Winthor<br />
        Edited in Remotion, built with Claude (AI) from Lauren's footage and the real game script
      </div>
    </AbsoluteFill>
  );
};

const Caption: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 6, dur - 6, dur], [0, 1, 1, 0], ease);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 34, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{maxWidth: 1600, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 44, lineHeight: 1.25, color: '#fff', background: 'rgba(29,27,24,0.86)', padding: '12px 28px', borderRadius: 10}}>{text}</div>
    </div>
  );
};

const SceneLabel: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [0, 12], [-40, 0], {...ease, easing: Easing.out(Easing.cubic)});
  const o = interpolate(frame, [0, 10, dur - 8, dur], [0, 1, 1, 0], ease);
  return (
    <div style={{position: 'absolute', left: 36, top: 30, opacity: o, transform: `translateX(${x}px)`, fontFamily: SERIF, fontSize: 34, fontWeight: 700, color: INK, background: GOLD, padding: '6px 18px', borderRadius: 6}}>{text}</div>
  );
};

export const Showcase: React.FC = () => {
  const runs: {text: string; from: number; to: number}[] = [];
  shots.forEach((s, i) => {
    const to = i + 1 < shots.length ? shots[i + 1].at : edit.length;
    if (!s.scene) return;
    const last = runs[runs.length - 1];
    if (last && last.text === s.scene) last.to = to; else runs.push({text: s.scene, from: s.at, to});
  });
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {shots.map((s, i) => {
        const end = i + 1 < shots.length ? shots[i + 1].at : edit.length;
        const dur = f(end) - f(s.at);
        return (
          <Sequence key={i} from={f(s.at)} durationInFrames={dur}>
            {s.kind === 'clip' ? <Clip s={s} dur={dur} /> : s.kind === 'map' ? <MapCard dur={dur} /> : s.kind === 'code' ? <CodeCard /> : s.kind === 'terminal' ? <TermCard /> : <EndCard />}
          </Sequence>
        );
      })}
      {runs.map((r, i) => (
        <Sequence key={`s${i}`} from={f(r.from)} durationInFrames={f(r.to) - f(r.from)}><SceneLabel text={r.text} dur={f(r.to) - f(r.from)} /></Sequence>
      ))}
      {(edit.captions as [number, number, string][]).map(([a, b, t], i) => (
        <Sequence key={`c${i}`} from={f(a)} durationInFrames={f(b) - f(a)}><Caption text={t} dur={f(b) - f(a)} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};
