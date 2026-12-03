import React from 'react';
import {Composition} from 'remotion';
import {Showcase} from './Showcase';
import edit from '../edit.json';
export const Root: React.FC = () => (
  <Composition id="Showcase" component={Showcase} durationInFrames={Math.round(edit.length * edit.fps)} fps={edit.fps} width={1920} height={1080} />
);
