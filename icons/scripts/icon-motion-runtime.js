/**
 * Shared browser motion runtime for animated SVG icons.
 * Designed for Laravel Blade / Livewire / Alpine (zero dependencies).
 *
 * Architecture:
 * - Pre-rendered static rest pose: icons at rest execute zero JS.
 * - Single shared cached script with delegated pointer/focus listeners.
 * - Color via currentColor / CSS variables (never hardcoded in JS).
 * - Trigger modes via data-icon-trigger="hover|parent|auto|none".
 * - Respects prefers-reduced-motion and fine-pointer hover gating.
 * - Damped-spring & sinusoidal WAAPI physics with mid-flight retargeting.
 * - Two-state toggle support via data-icon-state="on|off" (hover never previews click outcome).
 * - Rare opt-in attention loop (~2.5s initial wait, ~6s repeat, stops on interaction).
 */
(() => {
  if (typeof window === 'undefined' || window.__iconMotionInit) return;
  window.__iconMotionInit = true;

  const REDUCED = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FINE_POINTER = () => !window.matchMedia || window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  const EASE_OUT = 'cubic-bezier(0.22, 1, 0.36, 1)';
  const EASE_IN_OUT = 'cubic-bezier(0.77, 0, 0.175, 1)';
  const EASE_SPRING = 'cubic-bezier(0.34, 1.56, 0.64, 1)';

  function parseParts(svg) {
    try {
      return JSON.parse(svg.getAttribute('data-icon-motion') || '{}');
    } catch (_) {
      return {};
    }
  }

  function applyOrigin(el, origin) {
    el.style.transformBox = 'view-box';
    if (origin) {
      const [ox, oy] = String(origin).trim().split(/\s+/);
      el.style.transformOrigin = `${ox}px ${oy}px`;
    } else {
      el.style.transformOrigin = '50% 50%';
    }
  }

  // Damped spring impulse: starts at 0, peaks near 1, settles cleanly to 0
  function sampleImpulse(steps, hz = 1.8, z = 0.42) {
    const w = 2 * Math.PI * hz;
    const wd = w * Math.sqrt(Math.max(0.01, 1 - z * z));
    const vals = [];
    let peak = 0;
    for (let i = 0; i <= steps; i++) {
      const t = i / steps;
      const v = i === steps ? 0 : Math.exp(-z * w * t) * Math.sin(wd * t);
      if (Math.abs(v) > peak) peak = Math.abs(v);
      vals.push(v);
    }
    const norm = peak || 1;
    return vals.map((v) => v / norm);
  }

  // Damped sine oscillation: A * (1 - p) * sin(k * pi * p)
  function sampleSwing(steps, angle, cycles = 2.5) {
    const frames = [];
    for (let i = 0; i <= steps; i++) {
      const p = i / steps;
      const a = i === steps ? 0 : angle * (1 - p) * Math.sin(cycles * Math.PI * p);
      frames.push({ transform: `rotate(${a.toFixed(2)}deg)`, offset: p });
    }
    return frames;
  }

  function stopAnimations(svg) {
    svg.querySelectorAll('[data-part]').forEach((el) => {
      el.getAnimations().forEach((a) => a.cancel());
    });
  }

  function playIcon(svg, active) {
    if (REDUCED()) return;
    const spec = parseParts(svg);
    const parts = spec.parts || {};
    const baseDur = Number(spec.duration || 440);

    Object.entries(parts).forEach(([partName, cfg]) => {
      const nodes = svg.querySelectorAll(`[data-part="${CSS.escape(partName)}"]`);
      if (!nodes.length) return;

      const action = cfg.action;
      const dur = Number(cfg.duration || baseDur);
      const angle = Number(cfg.angle ?? 12);

      nodes.forEach((el) => {
        applyOrigin(el, cfg.origin);
        const current = getComputedStyle(el).transform;
        const fromT = current && current !== 'none' ? current : 'none';

        el.getAnimations().forEach((a) => a.cancel());

        // Interruptible two-state hold (e.g. folder flap, lid, chevron)
        if (action === 'open') {
          const toT = active ? `rotate(${angle}deg)` : 'rotate(0deg)';
          el.animate(
            [{ transform: fromT }, { transform: toT }],
            { duration: active ? dur : Math.round(dur * 0.78), easing: EASE_OUT, fill: 'forwards' }
          );
          return;
        }

        if (!active) {
          if (fromT !== 'none') {
            el.animate([{ transform: fromT }, { transform: 'none' }], {
              duration: Math.round(dur * 0.65),
              easing: EASE_OUT,
              fill: 'forwards',
            });
          }
          return;
        }

        // Semantic one-shot hover actions (return cleanly to rest)
        if (action === 'spin') {
          el.animate(
            [{ transform: 'rotate(0deg)' }, { transform: 'rotate(360deg)' }],
            { duration: dur, easing: EASE_IN_OUT }
          );
        } else if (action === 'swing' || action === 'wiggle') {
          const cycles = Number(cfg.cycles || (action === 'wiggle' ? 3 : 2.5));
          el.animate(sampleSwing(12, angle, cycles), { duration: dur, easing: 'linear' });
        } else if (action === 'shake') {
          const dx = Number(cfg.x ?? 1.8);
          const samples = sampleImpulse(10, 2.4, 0.35);
          el.animate(
            samples.map((v, i) => ({
              transform: `translate(${(v * dx).toFixed(2)}px, 0px)`,
              offset: i / (samples.length - 1),
            })),
            { duration: dur, easing: 'linear' }
          );
        } else if (action === 'bounce') {
          const dy = Number(cfg.y ?? -2.0);
          const samples = sampleImpulse(12, 1.8, 0.42);
          el.animate(
            samples.map((v, i) => ({
              transform: `translate(0px, ${(v * dy).toFixed(2)}px)`,
              offset: i / (samples.length - 1),
            })),
            { duration: dur, easing: 'linear' }
          );
        } else if (action === 'slide') {
          const x = Number(cfg.x || 0);
          const y = Number(cfg.y || 0);
          el.animate(
            [
              { transform: 'translate(0px, 0px)', offset: 0 },
              { transform: `translate(${x}px, ${y}px)`, offset: 0.45 },
              { transform: 'translate(0px, 0px)', offset: 1 },
            ],
            { duration: dur, easing: EASE_SPRING }
          );
        } else if (action === 'pulse') {
          const s = Number(cfg.scale || 1.12);
          el.animate(
            [
              { transform: 'scale(1)', offset: 0 },
              { transform: `scale(${s})`, offset: 0.42 },
              { transform: 'scale(1)', offset: 1 },
            ],
            { duration: dur, easing: EASE_OUT }
          );
        } else if (action === 'draw') {
          // Stroke self-draw using normalized pathLength="1"
          const targets = el.matches('path,line,polyline,polygon,circle,rect') ? [el] : Array.from(el.querySelectorAll('path,line,polyline,polygon,circle,rect'));
          targets.forEach((shape) => {
            shape.setAttribute('pathLength', '1');
            shape.style.strokeDasharray = '1';
            shape.animate(
              [{ strokeDashoffset: '1' }, { strokeDashoffset: '0' }],
              { duration: dur, easing: EASE_OUT }
            );
          });
        } else if (action === 'accent') {
          // Synchronized accent burst in the last ~20% of timeline
          const delay = Number(cfg.delay || 0);
          el.animate(
            [
              { opacity: 0.35, transform: 'scale(0.85)', offset: 0 },
              { opacity: 0.35, transform: 'scale(0.85)', offset: 0.68 },
              { opacity: 1, transform: 'scale(1.12)', offset: 0.86 },
              { opacity: 1, transform: 'scale(1)', offset: 1 },
            ],
            { duration: dur, delay, easing: EASE_OUT }
          );
        }
      });
    });
  }

  function findTriggerIcons(target) {
    if (!target || !(target instanceof Element)) return [];
    const results = [];
    if (target.matches('svg[data-icon-motion]')) {
      const mode = target.getAttribute('data-icon-trigger') || 'auto';
      if (mode !== 'none') results.push(target);
      return results;
    }
    const interactive = target.closest('a, button, [role="button"], [role="menuitem"], [role="tab"], [data-icon-group]');
    if (!interactive) return results;
    interactive.querySelectorAll('svg[data-icon-motion]').forEach((svg) => {
      const mode = svg.getAttribute('data-icon-trigger') || 'auto';
      if (mode === 'auto' || mode === 'parent') results.push(svg);
    });
    return results;
  }

  const activeSet = new WeakSet();

  function enter(e) {
    if (e.type === 'pointerenter' && !FINE_POINTER()) return;
    findTriggerIcons(e.target).forEach((svg) => {
      if (activeSet.has(svg)) return;
      activeSet.add(svg);
      svg.setAttribute('data-icon-interacted', '1');
      playIcon(svg, true);
    });
  }

  function leave(e) {
    findTriggerIcons(e.target).forEach((svg) => {
      if (!activeSet.has(svg)) return;
      activeSet.delete(svg);
      playIcon(svg, false);
    });
  }

  document.addEventListener('pointerenter', enter, true);
  document.addEventListener('pointerleave', leave, true);
  document.addEventListener('focusin', enter, true);
  document.addEventListener('focusout', leave, true);

  // Public helper for two-state toggles (click-driven, never previewed on hover)
  window.setIconState = function setIconState(svg, state) {
    if (!svg) return;
    svg.setAttribute('data-icon-state', state ? 'on' : 'off');
    if (REDUCED()) {
      stopAnimations(svg);
    }
  };

  // Rare opt-in attention loop: ~2.5s initial wait, ~6s repeat, stops immediately on interaction
  function startAttentionLoops() {
    if (REDUCED()) return;
    document.querySelectorAll('svg[data-icon-motion][data-icon-attention]').forEach((svg) => {
      if (svg.__iconAttnTimer) return;
      svg.__iconAttnTimer = window.setTimeout(function tick() {
        if (!document.contains(svg) || svg.getAttribute('data-icon-interacted') === '1' || REDUCED()) {
          stopAnimations(svg);
          return;
        }
        playIcon(svg, true);
        svg.__iconAttnTimer = window.setTimeout(tick, 6000);
      }, 2500);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', startAttentionLoops, { once: true });
  } else {
    startAttentionLoops();
  }
  // Livewire SPA navigation support
  document.addEventListener('livewire:navigated', startAttentionLoops);
})();
