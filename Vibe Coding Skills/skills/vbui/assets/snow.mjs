// Depth snow for Three.js: instanced ice plates with optical depth, bokeh and shutter trails.
// Adapted from render-depth-snow (MengTo/Skills, MIT), original algorithm by Meng To.
// Usage: const storm = addSnow(THREE, scene); storm.step(dt, width, height, { wind, focus, amount, zoom, night });

export function addSnow(THREE, world, seed = 57) {
  const random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
  const COUNT = 1450;

  const flakes = new THREE.InstancedBufferGeometry();
  const seeds = new Float32Array(COUNT * 4);
  for (let i = 0; i < seeds.length; i++) seeds[i] = random();

  flakes.setAttribute("position", new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3));
  flakes.setIndex([0, 1, 2, 0, 2, 3]);
  flakes.setAttribute("aSeed", new THREE.InstancedBufferAttribute(seeds, 4));

  // Radius, opacity, spin offset and mass are independent of fall speed and depth.
  const grains = new Float32Array(seeds.length);
  for (let i = 0; i < grains.length; i += 4) {
    grains[i] = 0.00061 + 0.00106 * random() ** 1.65;
    grains[i + 1] = 0.14 + 0.58 * random() ** 1.22;
    grains[i + 2] = random() * Math.PI * 2;
    grains[i + 3] = 0.55 + random() * 0.9;
  }
  flakes.setAttribute("aGrain", new THREE.InstancedBufferAttribute(grains, 4));

  const uniforms = {
    uTime: { value: 0 },
    uTravel: { value: 0 },
    uWind: { value: 0 },
    uShutter: { value: 0 },
    uResolution: { value: new THREE.Vector2(1, 1) },
    uScale: { value: 1 },
    uFocus: { value: 6.5 },
    uAmount: { value: 1 },
    uNight: { value: 0 }
  };

  const material = new THREE.ShaderMaterial({
    uniforms,
    transparent: true,
    depthWrite: false,
    vertexShader: `
      uniform float uTime, uTravel, uWind, uShutter, uScale, uFocus;
      uniform vec2 uResolution;
      attribute vec4 aSeed, aGrain;
      varying vec2 vCrystal, vTrail;
      varying float vCoc;
      varying vec4 vSurface;

      void main() {
        float rate = 0.82 + aSeed.w * 1.87;
        float phase = aGrain.z + uTime * rate;
        float lift = phase * 1.63 + aSeed.y * 18.0;
        float eddy = 0.77 * uTime + aSeed.x * 12.0 + aSeed.z * 8.0;

        // Depth lives in 4..13; flakes span 12.4 down to ~4.05.
        float depth = 12.4 - 8.35 * aSeed.z + 0.16 * sin(0.48 * lift);
        float proximity = 1.0 - smoothstep(4.0, 12.4, depth);

        float radius = max(0.78, uResolution.y * uScale * aGrain.x * mix(0.82, 1.42, proximity));
        float fallSpeed = (0.064 + 0.092 * aSeed.w) * (0.88 + 0.47 * proximity);
        float drift = (0.064 + 0.082 * proximity + 0.033 * aSeed.w) * aGrain.w;
        float flutter = 0.018 + 0.032 * aSeed.z;

        vec2 center = fract(aSeed.xy + vec2(
          -uTravel * drift + flutter * sin(phase) + 0.035 * cos(eddy),
          -uTime * fallSpeed + 0.009 * cos(lift) + 0.013 * sin(eddy)
        ));

        // Differentiate the unwrapped path so trails never jump at wraparound.
        vec2 velocity = vec2(
          -uWind * drift + flutter * rate * cos(phase) - 0.035 * 0.77 * sin(eddy),
          -fallSpeed - 0.009 * 1.63 * rate * sin(lift) + 0.013 * 0.77 * cos(eddy)
        ) * uResolution * 1.08;

        vec2 direction = normalize(velocity);
        vec2 side = vec2(direction.y, -direction.x);
        float exposure = min(length(velocity) * uShutter, 6.3 * radius);

        float spin = aSeed.y * 31.0 + uTime * (0.5 + 1.24 * aSeed.x) * sign(aSeed.x - 0.5) + 0.33 * sin(lift);
        mat2 tilt = mat2(cos(spin), -sin(spin), sin(spin), cos(spin));

        // Only flakes near the camera produce a broad, low-energy aperture image.
        float distanceToFocus = uFocus - depth;
        float blur = uResolution.y * uScale * (
          0.0045 * smoothstep(0.45, 2.52, distanceToFocus) +
          0.00112 * smoothstep(1.1, 5.7, -distanceToFocus)
        );
        vCoc = blur / radius;

        float extent = radius * 1.52 + blur + 0.8;
        vec2 offset = side * position.x * extent + direction * position.y * (extent + 0.5 * exposure);
        vCrystal = tilt * offset / radius;
        vTrail = tilt * direction * exposure / radius;

        vec4 projected = projectionMatrix * vec4(0.0, 0.0, -depth, 1.0);
        gl_Position = vec4((center * 2.0 - 1.0) * 1.08 + 2.0 * offset / uResolution, projected.z, 1.0);

        float opacity = aGrain.y * (0.67 + 0.33 * abs(sin(phase))) / sqrt(1.0 + 1.6 * vCoc * vCoc);
        vSurface = vec4(0.16 + 0.52 / radius, 0.42 + 0.43 * abs(cos(lift)), aSeed.x, opacity);
      }
    `,
    fragmentShader: `
      uniform float uNight;
      varying vec2 vCrystal, vTrail;
      varying float vCoc;
      varying vec4 vSurface;

      // A thin ice plate with uneven grains fused to two of its edges.
      float plate(vec2 p) {
        p = abs(p);
        return max(p.y, dot(p, vec2(0.866025, 0.5)));
      }

      float flake(vec2 p) {
        // Soft, slightly faceted aperture with a feathered outer contour.
        float aperture = mix(length(p), plate(p), 0.35) / (0.82 + vCoc);
        float bokeh = (1.0 - smoothstep(0.18, 1.04, aperture)) * 0.69;
        if (vCoc >= 1.55) return bokeh;
        p.y /= vSurface.y;
        float a = plate(p) - 0.77;
        float b = plate(p.yx - vec2(0.29, 0.68)) - 0.27 - 0.27 * vSurface.z;
        float c = plate(p - vec2(-0.54, -0.42)) - 0.42 + 0.21 * vSurface.z;
        float d = min(a, min(b, c));
        float edge = vSurface.x + 0.55 * vCoc;
        return mix(1.0 - smoothstep(-edge, edge, d), bokeh, smoothstep(0.42, 1.55, vCoc));
      }

      void main() {
        // Tapered shutter: brighter ridge, soft feathered tail. 9 samples over 36 ms.
        float coverage = 0.0;
        for (int i = 0; i < 9; i++) {
          float t = (float(i) - 4.0) * 0.125;
          coverage += flake(vCrystal - t * vTrail) * (1.0 + 0.61 * t - 2.8 * t * t);
        }
        // night blends toward a cooler, dimmer crystal tint for dark scenes.
        vec3 ice = mix(vec3(3.7, 4.1, 4.65), vec3(2.6, 3.6, 4.9), clamp(uNight, 0.0, 1.0));
        gl_FragColor = vec4(ice, coverage / 6.375 * vSurface.w);
      }
    `
  });

  const snow = new THREE.Mesh(flakes, material);
  snow.name = "DepthSnow";
  snow.frustumCulled = false;
  snow.renderOrder = 8;
  world.add(snow);

  let time = 0;
  let travel = 0;

  return {
    snow,
    uniforms,
    step(dt, width, height, { wind = 0.65, focus = 6.5, amount = 1, zoom = 0, night = 0 } = {}) {
      dt = THREE.MathUtils.clamp(dt, 0, 0.06);
      time += dt;
      travel += wind * dt;
      uniforms.uFocus.value = focus;
      uniforms.uAmount.value = amount;
      uniforms.uNight.value = THREE.MathUtils.clamp(night, 0, 1);
      snow.visible = amount > 0.001;
      uniforms.uTime.value = time;
      uniforms.uTravel.value = travel;
      uniforms.uWind.value = wind;
      uniforms.uResolution.value.set(width, height);
      uniforms.uScale.value = 1 - 0.4 * zoom;
      uniforms.uShutter.value = dt > 0 ? 0.036 : 0;
      const area = Math.sqrt((width * height) / (2560 * 1440));
      flakes.instanceCount = Math.min(
        COUNT,
        Math.round(830 * THREE.MathUtils.clamp(area, 0.5, 1.4) * (0.74 + 0.24 * Math.abs(wind)))
      );
    },
    dispose() {
      world.remove(snow);
      flakes.dispose();
      material.dispose();
    }
  };
}
