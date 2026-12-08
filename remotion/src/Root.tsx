import React from "react";
import { Composition } from "remotion";
import { SimonShort, SIMON_FRAMES } from "./videos/simon/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="SimonShort" component={SimonShort} durationInFrames={SIMON_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
