import React from 'react';
import {Composition} from 'remotion';
import {Guess, EDITS, framesOf} from './Guess';
import {Deag, DG, dgFrames} from './Deag';

export const RemotionRoot: React.FC = () => (
  <>
    {Object.keys(EDITS).map((id) => (
      <Composition key={id} id={`Guess-${id}`} component={Guess} defaultProps={{edit: id}} durationInFrames={framesOf(id)} fps={30} width={1080} height={1920} />
    ))}
    {Object.keys(DG).map((id) => (
      <Composition key={id} id={`Deag-${id}`} component={Deag} defaultProps={{edit: id}} durationInFrames={dgFrames(id)} fps={30} width={1080} height={1920} />
    ))}
  </>
);
