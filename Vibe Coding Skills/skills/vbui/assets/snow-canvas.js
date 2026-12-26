// Zero-dependency Canvas2D snow: depth layers, bokeh, short trails, DPR cap,
// reduced-motion still frame, visibility pause, ResizeObserver, dispose.
// Usage: import { mountSnow } from "./snow-canvas.js";
//        const snow = mountSnow(canvas, { count: 180, wind: 0.35 });

export function mountSnow(canvas, options = {}) {
  if (!canvas || typeof canvas.getContext !== "function") {
    throw new TypeError("mountSnow: a canvas element is required");
  }
  const ctx = canvas.getContext("2d", { alpha: true });
  if (!ctx) throw new Error("mountSnow: 2D canvas context unavailable");

  const config = {
    count: 180,
    wind: 0.35,
    amount: 1,
    speed: 1,
    maxDpr: 2,
    seed: 1337,
    color: "232, 240, 255",
    ...options
  };
  config.amount = clamp(config.amount, 0, 1);
  config.wind = clamp(config.wind, -1.5, 1.5);
  config.count = Math.max(20, Math.round(config.count));
  config.maxDpr = clamp(config.maxDpr, 1, 3);

  let seed = config.seed >>> 0;
  const rand = () => {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  };

  const POOL = Math.ceil(config.count * 1.7);
  const flakes = [];
  for (let i = 0; i < POOL; i++) {
    const z = Math.pow(rand(), 1.35);
    flakes.push({
      x: rand(),
      y: rand(),
      z,
      grain: 0.55 + rand() * 0.9,
      phase: rand() * Math.PI * 2,
      sway: 0.35 + rand() * 0.9,
      drift: 0.5 + rand() * 0.9,
      rate: 0.75 + rand() * 0.5,
      baseOpacity: 0.3 + rand() * 0.65,
      prevX: 0,
      prevY: 0,
      wrapped: true
    });
  }

  const crisp = makeSprite(32, 0.55);
  const bokeh = makeSprite(64, 0.06);

  let width = 1;
  let height = 1;
  let dpr = 1;
  let raf = 0;
  let last = 0;
  let time = 0;
  let disposed = false;
  let visible = true;
  let intersecting = true;
  let userPaused = false;
  let active = 0;
  let scale = 1;

  const reduceQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  let reduced = reduceQuery.matches;

  function clamp(v, lo, hi) {
    return Math.min(hi, Math.max(lo, v));
  }

  function makeSprite(size, softness) {
    const sprite = document.createElement("canvas");
    sprite.width = size;
    sprite.height = size;
    const sctx = sprite.getContext("2d");
    const r = size / 2;
    const g = sctx.createRadialGradient(r, r, r * softness, r, r, r);
    g.addColorStop(0, `rgba(${config.color}, 1)`);
    g.addColorStop(0.55, `rgba(${config.color}, 0.55)`);
    g.addColorStop(1, `rgba(${config.color}, 0)`);
    sctx.fillStyle = g;
    sctx.fillRect(0, 0, size, size);
    return sprite;
  }

  function updateActiveCount() {
    scale = clamp(width / 1280, 0.75, 1.3);
    const areaFactor = clamp((width * height) / (1440 * 900), 0.45, 1.5);
    active = Math.round(config.count * areaFactor * config.amount);
    active = clamp(active, 0, POOL);
  }

  function readSize() {
    const rect = canvas.getBoundingClientRect();
    const cssW = Math.max(1, rect.width || canvas.clientWidth || window.innerWidth);
    const cssH = Math.max(1, rect.height || canvas.clientHeight || window.innerHeight);
    dpr = clamp(window.devicePixelRatio || 1, 1, config.maxDpr);
    const nextW = Math.round(cssW * dpr);
    const nextH = Math.round(cssH * dpr);
    if (canvas.width === nextW && canvas.height === nextH && width === cssW && height === cssH) return false;
    canvas.width = nextW;
    canvas.height = nextH;
    width = cssW;
    height = cssH;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    updateActiveCount();
    for (let i = 0; i < active; i++) flakes[i].wrapped = true;
    return true;
  }

  function step(dt) {
    time += dt;
    const c = config;
    const moveScale = c.speed;
    for (let i = 0; i < active; i++) {
      const f = flakes[i];
      const depthBoost = 0.35 + 0.65 * f.z;
      const fall = (0.03 + 0.085 * f.z) * moveScale * f.rate;
      const wind = c.wind * (0.016 + 0.05 * f.z) * f.drift;
      const sway = Math.sin(time * (0.5 + f.z) * f.sway + f.phase) * (0.008 + 0.012 * f.z) * moveScale;
      const prevX = f.x;
      const prevY = f.y;
      let nx = f.x + (wind + sway) * dt * depthBoost;
      let ny = f.y + fall * dt;
      f.wrapped = false;
      if (nx > 1.02) {
        nx -= 1.04;
        f.wrapped = true;
      } else if (nx < -0.02) {
        nx += 1.04;
        f.wrapped = true;
      }
      if (ny > 1.03) {
        ny -= 1.06;
        f.wrapped = true;
        nx = rand();
      }
      f.x = nx;
      f.y = ny;
      f.prevX = prevX;
      f.prevY = prevY;
    }
  }

  function draw() {
    ctx.clearRect(0, 0, width, height);
    if (active <= 0) return;
    ctx.globalCompositeOperation = "source-over";
    for (let i = 0; i < active; i++) {
      const f = flakes[i];
      const z = f.z;
      const radius = (0.55 + 2.9 * z) * scale * f.grain;
      const px = f.x * width;
      const py = f.y * height;
      const twinkle = 0.78 + 0.22 * Math.sin(time * (0.8 + z * 1.6) + f.phase);
      const alpha = clamp(f.baseOpacity * (0.28 + 0.72 * z) * twinkle * config.amount, 0, 1);
      if (alpha < 0.01) continue;

      if (!f.wrapped && f.prevX !== 0 && f.prevY !== 0 && z > 0.3) {
        const ppx = f.prevX * width;
        const ppy = f.prevY * height;
        const trailAlpha = alpha * (0.1 + 0.22 * z);
        ctx.strokeStyle = `rgba(${config.color}, ${trailAlpha.toFixed(3)})`;
        ctx.lineWidth = Math.max(0.6, radius * 0.85);
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(ppx, ppy);
        ctx.lineTo(px, py);
        ctx.stroke();
      }

      ctx.globalAlpha = alpha;
      if (z > 0.74) {
        const r = radius * 2.6 * (0.75 + 0.25 * (z - 0.74) / 0.26) * (1 + 1.1 * (z - 0.74) * 4);
        ctx.drawImage(bokeh, px - r, py - r, r * 2, r * 2);
      } else {
        const r = radius * 2.2;
        ctx.drawImage(crisp, px - r, py - r, r * 2, r * 2);
      }
    }
    ctx.globalAlpha = 1;
  }

  function shouldRun() {
    return !disposed && !reduced && visible && intersecting && !userPaused;
  }

  function frame(now) {
    raf = 0;
    if (!shouldRun()) return;
    const dt = Math.min(0.05, Math.max(0, (now - last) / 1000));
    last = now;
    step(dt);
    draw();
    if (shouldRun()) raf = requestAnimationFrame(frame);
  }

  function start() {
    if (!shouldRun() || raf) return;
    last = performance.now();
    raf = requestAnimationFrame(frame);
  }

  function stop() {
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
  }

  function renderStill() {
    draw();
  }

  function refresh() {
    if (disposed) return;
    updateActiveCount();
    if (shouldRun()) {
      start();
    } else {
      stop();
      draw();
    }
  }

  function onVisibility() {
    visible = !document.hidden;
    if (visible) {
      last = performance.now();
      start();
    } else {
      stop();
    }
  }

  function onReduceChange(event) {
    reduced = event.matches;
    refresh();
  }

  function onResize() {
    if (disposed) return;
    readSize();
    if (reduced || !shouldRun()) draw();
  }

  const resizeObserver = typeof ResizeObserver === "function" ? new ResizeObserver(onResize) : null;
  if (resizeObserver) resizeObserver.observe(canvas);
  else window.addEventListener("resize", onResize);

  const intersectionObserver = typeof IntersectionObserver === "function"
    ? new IntersectionObserver((entries) => {
        for (const entry of entries) intersecting = entry.isIntersecting;
        if (intersecting) start();
        else stop();
      }, { threshold: 0 })
    : null;
  if (intersectionObserver) intersectionObserver.observe(canvas);

  document.addEventListener("visibilitychange", onVisibility);
  if (typeof reduceQuery.addEventListener === "function") {
    reduceQuery.addEventListener("change", onReduceChange);
  } else if (typeof reduceQuery.addListener === "function") {
    reduceQuery.addListener(onReduceChange);
  }

  readSize();
  if (reduced) draw();
  else start();

  return {
    setOptions(patch = {}) {
      if (disposed) return;
      if (patch.amount !== undefined) config.amount = clamp(Number(patch.amount), 0, 1);
      if (patch.wind !== undefined) config.wind = clamp(Number(patch.wind), -1.5, 1.5);
      if (patch.speed !== undefined) config.speed = clamp(Number(patch.speed), 0.1, 4);
      if (patch.count !== undefined) config.count = clamp(Math.round(Number(patch.count)), 20, POOL);
      refresh();
      if (!shouldRun()) draw();
    },
    setPaused(value) {
      if (disposed) return;
      userPaused = Boolean(value);
      if (userPaused) {
        stop();
        draw();
      } else {
        last = performance.now();
        start();
      }
    },
    resize() {
      onResize();
    },
    dispose() {
      if (disposed) return;
      disposed = true;
      stop();
      if (resizeObserver) resizeObserver.disconnect();
      else window.removeEventListener("resize", onResize);
      if (intersectionObserver) intersectionObserver.disconnect();
      document.removeEventListener("visibilitychange", onVisibility);
      if (typeof reduceQuery.removeEventListener === "function") {
        reduceQuery.removeEventListener("change", onReduceChange);
      } else if (typeof reduceQuery.removeListener === "function") {
        reduceQuery.removeListener(onReduceChange);
      }
    }
  };
}
