import React from 'react';
import {Composition} from 'remotion';
import {Guess, EDITS, framesOf} from './Guess';
import {RollADice} from './RollADice';

export const RemotionRoot: React.FC = () => (
  <>
    {Object.keys(EDITS).map((id) => (
      <Composition key={id} id={`Guess-${id}`} component={Guess} defaultProps={{edit: id}} durationInFrames={framesOf(id)} fps={30} width={1080} height={1920} />
    ))}
    <Composition id="RollADice" component={RollADice} durationInFrames={750} fps={30} width={1080} height={1920} />
  </>
);
