import * as T from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import fs from "node:fs";
function save(name, g) {
  if (g.index) g = g.toNonIndexed();
  const data = new Float32Array(g.attributes.position.count * 8);
  for (let i = 0; i < data.length / 8; i++) {
    let j = 8 * i;
    for (const key of ["position", "normal", "uv"]) {
      const a = g.attributes[key];
      for (let k = 0; k < a.itemSize; k++)
        data[j++] = a.array[i * a.itemSize + k];
    }
  }
  fs.writeFileSync("v2/cache/" + name + ".bin", Buffer.from(data.buffer));
}
save("box", new T.BoxGeometry());
save("soft", new RoundedBoxGeometry(1, 1, 1, 2, 0.13));
save("edge", new RoundedBoxGeometry(1, 1, 1, 2, 0.036));
save("plane", new T.PlaneGeometry());
save("page", new T.PlaneGeometry(1, 1, 48, 1));
save("ball", new T.SphereGeometry(0.5, 24, 16));
save("disc", new T.CylinderGeometry(0.5, 0.5, 1, 96).rotateX(Math.PI / 2));
save("ring", new T.TorusGeometry(0.48, 0.02, 12, 112));
save("wire", new T.TorusGeometry(0.495, 0.005, 8, 112));
save("tire", new T.TorusGeometry(0.36, 0.14, 12, 48));
save("cone", new T.ConeGeometry(0.5, 1, 32).rotateZ(Math.PI));
save("dome", new T.SphereGeometry(0.5, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2));
