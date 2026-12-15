import React from 'react';
import {Composition} from 'remotion';
import {Guess, EDITS, framesOf} from './Guess';
import GEN from './edits.gen.json';

export const RemotionRoot: React.FC = () => (
  <>
    {Object.keys(EDITS).filter((id) => (GEN as Record<string, unknown>)[id]).map((id) => (
      <Composition key={id} id={`Guess-${id}`} component={Guess} defaultProps={{edit: id}} durationInFrames={framesOf(id)} fps={30} width={1080} height={1920} />
    ))}
  </>
);
