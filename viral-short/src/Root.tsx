import React from 'react';
import {Composition} from 'remotion';
import {Guess, EDITS, framesOf} from './Guess';
import {Split, SPLIT_IDS, splitFrames} from './Split';

export const RemotionRoot: React.FC = () => (
  <>
    {Object.keys(EDITS).map((id) => (
      <Composition key={id} id={`Guess-${id}`} component={Guess} defaultProps={{edit: id}} durationInFrames={framesOf(id)} fps={30} width={1080} height={1920} />
    ))}
    {SPLIT_IDS.map((id) => (
      <Composition key={'s' + id} id={`Split-${id}`} component={Split} defaultProps={{edit: id}} durationInFrames={splitFrames(id)} fps={30} width={1080} height={1920} />
    ))}
  </>
);
