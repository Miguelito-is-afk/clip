import React from 'react';
import {Composition} from 'remotion';
import {Guess, EDITS, framesOf} from './Guess';
import {Aspire, AR, arFrames} from './Aspire';
import {Thumb, TH} from './Thumb';

export const RemotionRoot: React.FC = () => (
  <>
    {Object.keys(EDITS).map((id) => (
      <Composition key={id} id={`Guess-${id}`} component={Guess} defaultProps={{edit: id}} durationInFrames={framesOf(id)} fps={30} width={1080} height={1920} />
    ))}
    {Object.keys(AR).map((id) => (
      <Composition key={id} id={`Aspire-${id}`} component={Aspire} defaultProps={{edit: id}} durationInFrames={arFrames(id)} fps={30} width={1080} height={1440} />
    ))}
    {Object.keys(TH).map((id) => (
      <Composition key={id} id={`Thumb-${id}`} component={Thumb} defaultProps={{clip: id}} durationInFrames={1} fps={30} width={1080} height={1440} />
    ))}
  </>
);
