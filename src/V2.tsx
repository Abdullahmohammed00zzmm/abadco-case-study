import {
  AbsoluteFill,
  Audio,
  Composition,
  OffthreadVideo,
  Sequence,
  registerRoot,
  staticFile,
} from "remotion";
import cuts from "../v2/cuts.json";
function Timeline() {
  return (
    <AbsoluteFill>
      {Object.entries(cuts).map(([name, [start, end]]) => (
        <Sequence
          key={name}
          name={name}
          from={start}
          durationInFrames={end - start}
        >
          <OffthreadVideo src={staticFile(name + ".mp4")} muted />
        </Sequence>
      ))}
      {["voice", "effects"].map((track) => (
        <Audio key={track} src={staticFile(track + ".wav")} />
      ))}
    </AbsoluteFill>
  );
}
registerRoot(() => (
  <Composition
    id="Abadco-V2"
    component={Timeline}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={5199}
  />
));
