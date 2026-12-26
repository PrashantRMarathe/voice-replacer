import React from "react";
import { Composition, registerRoot } from "remotion";
import { fps, height, width } from "../../theme";
import { PokaYokeFilm, POKA_YOKE_FILM_DURATION } from "./PokaYokeFilm";

// Own entry point for the sample, so Root.tsx stays untouched.
registerRoot(() => <Composition id="PokaYokeFilm" component={PokaYokeFilm} durationInFrames={POKA_YOKE_FILM_DURATION} fps={fps} width={width} height={height} />);
