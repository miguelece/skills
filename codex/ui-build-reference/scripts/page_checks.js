// In-page measures for a design language's script checks.
//
// One async function expression. `check_page.py` evaluates it inside the
// rendered page with a config naming each rule, the probe that measures it
// and the probe's parameters, all read from the language file. Each probe
// is a generic measure; which rules a page is held to, and at what values,
// is the language's to say, not this file's.
//
// Returns { results: { <rule id>: { passed, applies, detail, unmeasured } } }.
// A probe that finds nothing to measure returns applies: false, and the rule
// stays out of the page's checks. What a probe met and could not measure, such
// as text over a picture, is counted under `unmeasured`. A probe that throws
// is reported with `error`.
//
// `shared` is an object the caller may pass to receive the helpers its own
// checks need.
//
// The probes read the DOM, computed styles and the style sheets the page can
// read. They scroll the page once, top to bottom, to see scroll-triggered
// reveals, and return it to the top.
async (config, shared = {}) => {
  const sleep = (ms) => new Promise((done) => setTimeout(done, ms));
  const VW = window.innerWidth;
  const VH = window.innerHeight;

  // ---- colour ------------------------------------------------------------
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = 1;
  const pen = canvas.getContext('2d', { willReadFrequently: true });
  const colourCache = new Map();
  function parseColour(text) {
    if (!text || text === 'transparent') return { r: 0, g: 0, b: 0, a: 0 };
    if (colourCache.has(text)) return colourCache.get(text);
    pen.clearRect(0, 0, 1, 1);
    pen.fillStyle = '#000';
    pen.fillStyle = text;
    pen.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = pen.getImageData(0, 0, 1, 1).data;
    const colour = { r, g, b, a: a / 255 };
    colourCache.set(text, colour);
    return colour;
  }
  const linear = (v) => {
    const s = v / 255;
    return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  };
  function luminance(c) {
    return 0.2126 * linear(c.r) + 0.7152 * linear(c.g) + 0.0722 * linear(c.b);
  }
  function contrast(a, b) {
    const [x, y] = [luminance(a), luminance(b)].sort((p, q) => q - p);
    return (x + 0.05) / (y + 0.05);
  }
  function blend(top, under) {
    const a = top.a;
    return {
      r: top.r * a + under.r * (1 - a),
      g: top.g * a + under.g * (1 - a),
      b: top.b * a + under.b * (1 - a),
      a: 1,
    };
  }
  function oklch(c) {
    const r = linear(c.r), g = linear(c.g), b = linear(c.b);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
    const m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
    const s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    const L = 0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s;
    const A = 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s;
    const B = 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s;
    const C = Math.sqrt(A * A + B * B);
    let H = (Math.atan2(B, A) * 180) / Math.PI;
    if (H < 0) H += 360;
    return { l: L, c: C, h: H };
  }
  const inRange = (v, [lo, hi]) => v >= lo && v <= hi;
  function hueIn(h, [lo, hi]) {
    return lo <= hi ? h >= lo && h <= hi : h >= lo || h <= hi;
  }
  const hueGap = (a, b) => Math.min(Math.abs(a - b), 360 - Math.abs(a - b));

  // ---- elements ----------------------------------------------------------
  const style = (el, pseudo) => getComputedStyle(el, pseudo || null);
  function opacityChain(el) {
    let value = 1;
    for (let node = el; node && node.nodeType === 1; node = node.parentElement) {
      value *= parseFloat(style(node).opacity);
    }
    return value;
  }
  function isVisible(el) {
    const cs = style(el);
    if (cs.display === 'none' || cs.visibility !== 'visible') return false;
    const rect = el.getBoundingClientRect();
    if (rect.width < 1 || rect.height < 1) return false;
    return opacityChain(el) > 0.05;
  }
  function ownText(el) {
    let text = '';
    for (const node of el.childNodes) {
      if (node.nodeType === 3) text += node.textContent;
    }
    return text.replace(/\s+/g, ' ').trim();
  }
  const visibleText = (el) => (el.innerText || '').replace(/\s+/g, ' ').trim();
  function pageBox(el) {
    const rect = el.getBoundingClientRect();
    return {
      top: rect.top + window.scrollY,
      bottom: rect.bottom + window.scrollY,
      left: rect.left,
      right: rect.right,
      width: rect.width,
      height: rect.height,
    };
  }
  // Shown at all: no ancestor takes it, or a view that holds it, off the page.
  // An element that blinks by its own visibility is still shown.
  function isRendered(el) {
    const parent = el.parentElement;
    return el.checkVisibility() && !(parent && style(parent).visibility === 'hidden'
      && style(el).visibility === 'hidden');
  }
  function effectiveBackground(el) {
    const layers = [];
    let image = false;
    for (let node = el; node && node.nodeType === 1; node = node.parentElement) {
      const cs = style(node);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') image = true;
      const colour = parseColour(cs.backgroundColor);
      if (colour.a > 0) layers.push(colour);
      if (colour.a >= 0.999) break;
    }
    let result = { r: 255, g: 255, b: 255, a: 1 };
    for (let i = layers.length - 1; i >= 0; i -= 1) result = blend(layers[i], result);
    return { colour: result, image };
  }
  // A shape an SVG draws, with a fill or a line that shows. Its box says where
  // the drawing is; the box of the whole SVG can be mostly empty.
  const SHAPES = 'path, rect, circle, ellipse, polygon, polyline, line, image, use';
  function isDrawnShape(el) {
    if (!el.matches(SHAPES) || !el.closest('svg')) return false;
    if (el.closest('defs, clipPath, mask, pattern, marker, symbol')) return false;
    const cs = style(el);
    const paints = (value) => value !== 'none' && (/url\(/.test(value) || parseColour(value).a > 0.05);
    return (el.matches('image, use') || paints(cs.fill) || paints(cs.stroke))
      && cs.visibility === 'visible' && opacityChain(el) > 0.05;
  }
  const isPicture = (el) => (el.matches('img, canvas, video') && opacityChain(el) > 0.05)
    || /url\(/.test(style(el).backgroundImage) || isDrawnShape(el);
  // A picture or gradient that a positioned element's ::before or ::after lays
  // over the point. The hit test names only the element, so the box is worked out.
  function pseudoPicture(el, x, y) {
    return style(el).position !== 'static' && ['::before', '::after'].some((pseudo) => {
      const cs = style(el, pseudo);
      if (cs.content === 'none' || cs.backgroundImage === 'none'
        || !/absolute|fixed/.test(cs.position)) return false;
      const host = el.getBoundingClientRect();
      const left = host.left + el.clientLeft + parseFloat(cs.left);
      const top = host.top + el.clientTop + parseFloat(cs.top);
      return x >= left && x <= left + parseFloat(cs.width)
        && y >= top && y <= top + parseFloat(cs.height);
    });
  }
  // For each text element that lies over a picture, 'all' or 'part' of it. The
  // browser's own hit test gives what is painted beneath each line of text, so
  // the page is scrolled to each one and back before anything can redraw.
  let pictureMap = null;
  function overPictures() {
    if (pictureMap) return pictureMap;
    pictureMap = new Map();
    const from = [window.scrollX, window.scrollY];
    // Decoration is often closed to the pointer, and so to the hit test.
    const open = new CSSStyleSheet();
    open.replaceSync('*, *::before, *::after { pointer-events: auto !important }');
    document.adoptedStyleSheets = [...document.adoptedStyleSheets, open];
    const pictureAt = (el, x, y) => {
      const stack = document.elementsFromPoint(x, y);
      const own = stack.indexOf(el);
      if (own < 0) return null;
      for (const under of stack.slice(own)) {
        if (isPicture(under) || pseudoPicture(under, x, y)) return true;
        if (parseColour(style(under).backgroundColor).a >= 0.999) return false;
      }
      return false;
    };
    for (const el of textEls()) {
      const box = el.getBoundingClientRect();
      if (box.top < 0 || box.bottom > VH) {
        window.scrollTo({ left: from[0], behavior: 'instant',
          top: window.scrollY + box.top + box.height / 2 - VH / 2 });
      }
      const range = document.createRange();
      const found = [];
      for (const node of el.childNodes) {
        if (node.nodeType !== 3 || !node.textContent.trim()) continue;
        range.selectNodeContents(node);
        for (const line of range.getClientRects()) {
          for (const share of [0.02, 0.25, 0.5, 0.75, 0.98]) {
            found.push(pictureAt(el, line.left + line.width * share, line.top + line.height / 2));
          }
        }
      }
      const seen = found.filter((at) => at !== null);
      if (seen.includes(true)) pictureMap.set(el, seen.includes(false) ? 'part' : 'all');
    }
    window.scrollTo({ left: from[0], top: from[1], behavior: 'instant' });
    document.adoptedStyleSheets = document.adoptedStyleSheets.filter((sheet) => sheet !== open);
    return pictureMap;
  }
  shared.overPictures = overPictures;
  function lineCount(el) {
    const cs = style(el);
    let lh = parseFloat(cs.lineHeight);
    if (Number.isNaN(lh)) lh = parseFloat(cs.fontSize) * 1.2;
    const rect = el.getBoundingClientRect();
    const box = rect.height - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    return Math.max(1, Math.round(box / lh));
  }
  function textLines(el) {
    const range = document.createRange();
    range.selectNodeContents(el);
    const tops = [];
    for (const rect of range.getClientRects()) {
      const middle = rect.top + rect.height / 2;
      if (rect.width > 0 && !tops.some((t) => Math.abs(t - middle) < 6)) tops.push(middle);
    }
    return tops.length;
  }
  const INTERACTIVE = 'a[href], button, input:not([type="hidden"]), select, textarea, '
    + '[role="button"], [role="link"], [role="tab"], [role="menuitem"], [tabindex]';
  const FIELDS = 'input:not([type="hidden"]):not([type="submit"]):not([type="button"])'
    + ':not([type="reset"]):not([type="image"]), select, textarea';
  const BUTTONS = 'button, [role="button"], input[type="submit"], input[type="button"]';
  function isButtonLike(el) {
    if (el.matches(BUTTONS)) return true;
    if (!el.matches('a[href]')) return false;
    const cs = style(el);
    const fill = parseColour(cs.backgroundColor).a > 0.5;
    const border = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none';
    return (fill || border) && parseFloat(cs.paddingLeft) >= 8;
  }
  function isCard(el) {
    if (el.matches('button, a, input, select, textarea, img, svg, li, td, th, tr')) return false;
    const cs = style(el);
    const rect = el.getBoundingClientRect();
    if (rect.width < 120 || rect.height < 60) return false;
    if (rect.width > VW * 0.95) return false;
    if (parseFloat(cs.borderTopLeftRadius) < 4) return false;
    if (parseFloat(cs.paddingTop) < 12 && parseFloat(cs.paddingLeft) < 12) return false;
    const border = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none';
    const shadow = cs.boxShadow && cs.boxShadow !== 'none';
    const own = parseColour(cs.backgroundColor);
    const parent = el.parentElement ? effectiveBackground(el.parentElement).colour : own;
    const fill = own.a > 0.5 && contrast(blend(own, parent), parent) > 1.04;
    return border || shadow || fill;
  }
  function wordsOf(text) {
    return text.split(/\s+/).filter(Boolean);
  }
  const sample = (list, n = 5) => list.slice(0, n);
  const describe = (el) => {
    const text = visibleText(el).slice(0, 40);
    return el.tagName.toLowerCase() + (text ? ` "${text}"` : '');
  };
  const unmeasuredList = (els) => (els.length
    ? { count: els.length, sample: sample(els).map(describe) } : null);
  shared.unmeasuredList = unmeasuredList;

  // ---- the page's style rules --------------------------------------------
  function styleRules() {
    const out = [];
    const walk = (rules, media) => {
      for (const rule of rules) {
        // A style rule can hold nested rules, so it is recorded as well as
        // walked; a conditional rule only wraps the rules inside it.
        if (rule.style || rule instanceof CSSKeyframesRule) out.push({ rule, media });
        if (rule.cssRules && !(rule instanceof CSSKeyframesRule)) {
          const condition = rule.conditionText || (rule.media && rule.media.mediaText) || '';
          walk(rule.cssRules, condition ? media.concat(condition) : media);
        }
      }
    };
    for (const sheet of document.styleSheets) {
      try {
        walk(sheet.cssRules, []);
      } catch (error) {
        // A cross-origin sheet cannot be read; its rules go unmeasured.
      }
    }
    return out;
  }
  const RULES = styleRules();
  const durationsMs = (text) => (text || '0s').split(',').map((part) => {
    const value = parseFloat(part);
    return part.trim().endsWith('ms') ? value : value * 1000;
  });

  const all = Array.from(document.body.querySelectorAll('*'));
  let visible = all.filter(isVisible);
  const textEls = () => visible.filter((el) => ownText(el).length > 0
    && !el.closest('script, style, noscript, svg, code, pre'));
  const firstViewport = (el) => el.getBoundingClientRect().top + window.scrollY < VH;
  const hero = (() => {
    const h1 = document.querySelector('h1');
    if (!h1 || pageBox(h1).top > VH) return null;
    return h1.closest('section, header, [class*="hero" i], main > *') || h1.parentElement;
  })();

  // ---- before any scroll: the load state ---------------------------------
  const before = {};
  if (hero) {
    const heroEls = [hero, ...hero.querySelectorAll('h1, h2, p, img, picture, video, a, button')];
    before.hiddenHero = heroEls
      .filter((el) => pageBox(el).top < VH && style(el).display !== 'none')
      .filter((el) => opacityChain(el) < 0.05 && style(el).visibility === 'visible')
      .map(describe);
  }
  const sections = Array.from(document.querySelectorAll('main > *, body > section, main section'))
    .filter((el, i, list) => list.indexOf(el) === i && style(el).display !== 'none')
    .filter((el) => pageBox(el).top >= VH * 0.9);
  const hiddenAtLoad = (section) => {
    const parts = [section, ...section.querySelectorAll('h2, h3, p, img, li, article, div')];
    return parts.some((el) => el.getBoundingClientRect().height > 0
      && (parseFloat(style(el).opacity) < 0.1));
  };
  before.waiting = new Set(sections.filter(hiddenAtLoad));

  // ---- scroll through, then measure the settled page ---------------------
  // What a page draws as it is scrolled can be gone again at the top, so the
  // largest box each drawing took is noted on the way. Returns whether any grew.
  const drawings = new Map();
  const noteDrawings = () => {
    let grew = false;
    for (const el of document.querySelectorAll('svg *, img, canvas, video')) {
      const box = pageBox(el);
      if (box.width < 1 || box.height < 1) continue;
      const known = drawings.get(el);
      if (known && known.width * known.height >= box.width * box.height) continue;
      if (!(el.closest('svg') ? isDrawnShape(el) : isVisible(el))) continue;
      drawings.set(el, box);
      grew = true;
    }
    return grew;
  };
  const height = document.documentElement.scrollHeight;
  for (let y = 0; y < height; y += Math.round(VH * 0.6)) {
    window.scrollTo(0, y);
    await sleep(80);
    noteDrawings();
  }
  window.scrollTo(0, height);
  await sleep(400);
  noteDrawings();
  // A drawing can follow the scroll at its own pace: wait until none has grown
  // for 0.6 seconds, for at most three.
  if (document.querySelector('svg')) {
    for (let i = 0, still = 0; i < 15 && still < 3; i += 1) {
      await sleep(200);
      still = noteDrawings() ? 0 : still + 1;
    }
  }
  const revealed = Array.from(before.waiting).filter((section) => !hiddenAtLoad(section));

  // Two scroll positions, read after any reveal has settled, for parallax. A
  // slow reveal caught halfway would read as movement with the scroll, so each
  // reading waits for the animations that end, for at most two seconds.
  const settled = () => Promise.race([sleep(2000), Promise.all(
    document.getAnimations()
      .filter((a) => a.timeline === document.timeline && a.playState === 'running'
        && a.effect.getComputedTiming().endTime !== Infinity)
      .map((a) => a.finished.catch(() => null)))]);
  const midY = Math.max(0, Math.round(height / 2 - VH));
  const transformsAt = async (y) => {
    window.scrollTo(0, y);
    await sleep(300);
    await settled();
    const map = new Map();
    for (const el of all) {
      const cs = style(el);
      if (cs.position === 'fixed' || cs.position === 'sticky') continue;
      map.set(el, cs.transform + '|' + cs.translate + '|' + cs.backgroundPosition);
    }
    return map;
  };
  const atMid = await transformsAt(midY);
  const atLower = await transformsAt(midY + Math.round(VH * 0.4));
  window.scrollTo(0, 0);
  await sleep(300);
  visible = all.filter(isVisible);

  // ---- probes ------------------------------------------------------------
  const PROBES = {
    'text-contrast'(p) {
      const failing = [];
      const unmeasured = [];
      let measured = 0;
      for (const el of textEls()) {
        const cs = style(el);
        // Transparent text is a copy that sizes a field, not text to read.
        if (parseColour(cs.color).a === 0) continue;
        const back = effectiveBackground(el);
        const over = back.image ? 'all' : overPictures().get(el);
        if (over) unmeasured.push(el);
        // Text partly clear of a picture is still held to the ground it is on.
        if (over === 'all') continue;
        const ink = blend(parseColour(cs.color), back.colour);
        const size = parseFloat(cs.fontSize);
        const large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight, 10) >= 700);
        const ratio = contrast(ink, back.colour);
        measured += 1;
        if (ratio < (large ? p.large : p.normal)) {
          failing.push(`${describe(el)} at ${ratio.toFixed(2)}:1`);
        }
      }
      return { passed: failing.length === 0, applies: measured > 0,
        unmeasured: unmeasuredList(unmeasured),
        detail: { failing: failing.length, measured, sample: sample(failing) } };
    },

    'field-contrast'(p) {
      const failing = [];
      const unmeasured = [];
      const fields = visible.filter((el) => el.matches(FIELDS)
        && !el.matches('[type="checkbox"], [type="radio"], [type="range"], [type="color"]'));
      for (const el of fields) {
        const edge = (box) => {
          const cs = style(box);
          const around = effectiveBackground(box.parentElement).colour;
          const fill = parseColour(cs.backgroundColor);
          let ratio = fill.a > 0 ? contrast(blend(fill, around), around) : 1;
          if (parseFloat(cs.borderBottomWidth) > 0 && cs.borderBottomStyle !== 'none') {
            ratio = Math.max(ratio,
              contrast(blend(parseColour(cs.borderBottomColor), around), around));
          }
          return ratio;
        };
        // A shape as large as the field is its edge drawn, not an icon in it.
        const rect = el.getBoundingClientRect();
        const framed = (box) => Array.from(box.querySelectorAll('svg *')).some((shape) => {
          const drawn = shape.getBoundingClientRect();
          return drawn.width >= rect.width * 0.9 && drawn.height >= rect.height * 0.9
            && isDrawnShape(shape);
        });
        // A bare field inside a drawn box is bounded by that box, when the
        // box holds no other field.
        let best = edge(el);
        let drawnEdge = false;
        for (let box = el.parentElement, i = 0; box && box !== document.body && i < 2
          && box.querySelectorAll(FIELDS).length === 1; box = box.parentElement, i += 1) {
          best = Math.max(best, edge(box));
          drawnEdge = drawnEdge || framed(box);
        }
        if (best >= p.min) continue;
        if (drawnEdge) unmeasured.push(el);
        else failing.push(`${describe(el)} at ${best.toFixed(2)}:1`);
      }
      return { passed: failing.length === 0, applies: fields.length > unmeasured.length,
        unmeasured: unmeasuredList(unmeasured),
        detail: { failing: failing.length, sample: sample(failing) } };
    },

    'status-has-text'() {
      const failing = [];
      for (const el of visible) {
        if (el.children.length > 0 && !el.querySelector('svg')) continue;
        const rect = el.getBoundingClientRect();
        if (rect.width > 48 || rect.height > 48 || rect.width < 4) continue;
        const fill = oklch(parseColour(style(el).backgroundColor));
        if (parseColour(style(el).backgroundColor).a < 0.5 || fill.c < 0.06) continue;
        if (visibleText(el) || el.getAttribute('aria-label') || el.getAttribute('title')) continue;
        const parent = el.parentElement;
        if (parent && visibleText(parent)) continue;
        failing.push(describe(el));
      }
      return { passed: failing.length === 0, applies: true,
        detail: { failing: failing.length, sample: sample(failing) } };
    },

    'target-size'(p) {
      const failing = [];
      const targets = visible.filter((el) => el.matches(INTERACTIVE));
      const circleClear = (el, rect) => {
        const x = rect.left + rect.width / 2;
        const y = rect.top + rect.height / 2;
        return targets.every((other) => {
          if (other === el || other.contains(el) || el.contains(other)) return true;
          const o = other.getBoundingClientRect();
          const dx = Math.max(o.left - x, 0, x - o.right);
          const dy = Math.max(o.top - y, 0, y - o.bottom);
          const small = o.width < p.min || o.height < p.min;
          const centres = Math.hypot(o.left + o.width / 2 - x, o.top + o.height / 2 - y);
          return Math.hypot(dx, dy) >= p.min / 2 && (!small || centres >= p.min);
        });
      };
      for (const el of targets) {
        const rect = el.getBoundingClientRect();
        if (rect.width >= p.min - 0.5 && rect.height >= p.min - 0.5) continue;
        const label = Array.from(el.labels || []).map((l) => l.getBoundingClientRect())
          .some((l) => l.width >= p.min - 0.5 && l.height >= p.min - 0.5);
        if (label || circleClear(el, rect)) continue;
        if (el.matches('a') && style(el).display === 'inline') {
          const block = el.closest('p, li, td, dd, figcaption, blockquote');
          if (block && visibleText(block).length > visibleText(el).length + 10) continue;
        }
        failing.push(`${describe(el)} at ${Math.round(rect.width)}x${Math.round(rect.height)}`);
      }
      return { passed: failing.length === 0, applies: targets.length > 0,
        detail: { failing: failing.length, sample: sample(failing) } };
    },

    'visible-labels'() {
      const failing = [];
      const fields = visible.filter((el) => el.matches(FIELDS));
      for (const el of fields) {
        let labelled = false;
        for (const label of el.labels || []) {
          if (isVisible(label) && visibleText(label)) labelled = true;
        }
        for (const id of (el.getAttribute('aria-labelledby') || '').split(/\s+/)) {
          const label = id && document.getElementById(id);
          if (label && isVisible(label) && visibleText(label)) labelled = true;
        }
        if (!labelled) failing.push(describe(el) + ` (${el.getAttribute('placeholder') || 'no text'})`);
      }
      return { passed: failing.length === 0, applies: fields.length > 0,
        detail: { failing: failing.length, sample: sample(failing) } };
    },

    'focus-ring'() {
      // Without focus on the page no control matches `:focus`, so nothing
      // could be measured; an error says so, where a failure would not be true.
      if (!document.hasFocus()) throw new Error('the page does not hold focus');
      const failing = [];
      const controls = visible.filter((el) => el.matches(INTERACTIVE)
        && el.tabIndex >= 0).slice(0, 60);
      const face = (el, pseudo) => {
        const cs = style(el, pseudo);
        return [cs.outlineStyle, cs.outlineWidth, cs.outlineColor, cs.boxShadow,
          cs.borderTopColor, cs.borderBottomColor, cs.backgroundColor,
          cs.textDecorationLine, cs.color].join('|');
      };
      // A hidden radio's ring is often drawn on its label, a card link's on
      // its card, so the elements around the control are read as well.
      const look = (el) => {
        const around = [el, el.nextElementSibling, ...(el.labels || [])];
        for (let node = el.parentElement, i = 0; node && i < 3; node = node.parentElement, i += 1) {
          around.push(node);
        }
        return around.filter(Boolean).map((node) => face(node) + face(node, '::before')
          + face(node, '::after')).join('/');
      };
      const active = document.activeElement;
      for (const el of controls) {
        const plain = look(el);
        el.focus({ preventScroll: true, focusVisible: true });
        if (document.activeElement !== el) continue;
        const focused = look(el);
        const cs = style(el);
        const ring = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0;
        if (!ring && focused === plain) failing.push(describe(el));
        el.blur();
      }
      if (active && active.focus) active.focus({ preventScroll: true });
      return { passed: failing.length === 0, applies: controls.length > 0,
        detail: { failing: failing.length, tested: controls.length, sample: sample(failing) } };
    },

    'reduced-motion'() {
      const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reduced) {
        const running = document.getAnimations().filter((a) => {
          const timing = a.effect && a.effect.getComputedTiming();
          return a.playState === 'running' && timing
            && (timing.iterations === Infinity || timing.duration > 50);
        }).map((a) => (a.effect.target ? describe(a.effect.target) : a.animationName || 'animation'));
        const hidden = textEls().length === 0 ? [] : all
          .filter((el) => ownText(el).length >= 20 && style(el).display !== 'none'
            && style(el).visibility === 'visible'
            && el.getBoundingClientRect().height > 0 && opacityChain(el) < 0.05)
          .map(describe);
        return { passed: running.length === 0 && hidden.length === 0, applies: true,
          detail: { mode: 'emulated', running: sample(running), hidden: sample(hidden) } };
      }
      const moving = all.some((el) => {
        const cs = style(el);
        return cs.animationName !== 'none'
          || durationsMs(cs.transitionDuration).some((ms) => ms > 0);
      }) || RULES.some(({ rule }) => rule instanceof CSSKeyframesRule);
      const handled = RULES.some(({ media }) => media.join(' ').includes('prefers-reduced-motion'))
        || Array.from(document.scripts).some((s) => s.textContent.includes('prefers-reduced-motion'));
      return { passed: !moving || handled, applies: moving,
        detail: { mode: 'style sheets', handled } };
    },

    'animated-properties'() {
      const LAYOUT = /^(all|width|height|min-|max-|top|left|right|bottom|inset|margin|padding|border-(top-|right-|bottom-|left-)?width|font-size|line-height|letter-spacing|gap|row-gap|column-gap|grid|flex)/;
      const failing = new Set();
      for (const el of all) {
        const cs = style(el);
        const props = cs.transitionProperty.split(',').map((s) => s.trim());
        const times = durationsMs(cs.transitionDuration);
        props.forEach((prop, i) => {
          if ((times[i % times.length] || 0) > 0 && LAYOUT.test(prop)) {
            failing.add(`transition: ${prop} on ${describe(el)}`);
          }
        });
      }
      for (const { rule } of RULES) {
        if (!(rule instanceof CSSKeyframesRule)) continue;
        for (const frame of rule.cssRules) {
          for (let i = 0; i < frame.style.length; i += 1) {
            const prop = frame.style[i];
            if (LAYOUT.test(prop)) failing.add(`@keyframes ${rule.name}: ${prop}`);
          }
        }
      }
      const list = Array.from(failing);
      return { passed: list.length === 0, applies: true,
        detail: { failing: list.length, sample: sample(list) } };
    },

    'hero-visible'() {
      if (!hero) return { passed: true, applies: false };
      const animated = [];
      for (let node = hero.querySelector('h1'); node && node !== document.body; node = node.parentElement) {
        for (const animation of node.getAnimations()) {
          const frames = animation.effect && animation.effect.getKeyframes ? animation.effect.getKeyframes() : [];
          if (frames.length && parseFloat(frames[0].opacity) === 0) animated.push(describe(node));
        }
      }
      const failing = before.hiddenHero.concat(animated);
      return { passed: failing.length === 0, applies: true,
        detail: { hidden_at_load: sample(failing) } };
    },

    // Behind a menu is where a narrow window keeps its navigation, so the rule
    // holds only from the width the language calls desktop, 1024 by default.
    'nav-visible'(p) {
      if (VW < (p.min_width || 1024)) return { passed: true, applies: false };
      const navs = Array.from(document.querySelectorAll('nav, [role="navigation"], header'))
        .filter((el) => el.querySelectorAll('a[href]').length >= 2);
      if (navs.length === 0) return { passed: true, applies: false };
      const shown = navs.some((nav) => Array.from(nav.querySelectorAll('a[href]'))
        .some((a) => isVisible(a) && visibleText(a)));
      return { passed: shown, applies: true, detail: { viewport: `${VW}x${VH}` } };
    },

    'broken-visuals'(p) {
      const failing = [];
      for (const img of document.images) {
        if (!isVisible(img)) continue;
        const src = img.getAttribute('src');
        if (!src && !img.srcset) failing.push('img with no src');
        else if (img.complete && img.naturalWidth === 0) failing.push(`broken image ${src}`);
      }
      const text = document.body.innerText || '';
      for (const source of p.placeholders || []) {
        const match = text.match(new RegExp(source, 'i'));
        if (match) failing.push(`placeholder "${match[0]}"`);
      }
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'accent-hues'(p) {
      const families = [];
      const area = VW * Math.max(VH, document.documentElement.scrollHeight);
      const add = (colourText, weight, el) => {
        const c = parseColour(colourText);
        if (c.a < 0.3) return;
        const o = oklch(c);
        if (o.c < p.min_chroma) return;
        let family = families.find((f) => hueGap(f.h, o.h) <= p.hue_gap);
        if (!family) {
          family = { h: o.h, weight: 0, count: 0, sample: colourText, colour: c };
          families.push(family);
        }
        family.weight += weight;
        family.count += 1;
        if (el && !family.el) family.el = el;
      };
      for (const el of visible) {
        const cs = style(el);
        const rect = el.getBoundingClientRect();
        add(cs.backgroundColor, rect.width * rect.height, el);
        // A character covers about half an em of width.
        if (ownText(el)) add(cs.color, ownText(el).length * 0.5 * parseFloat(cs.fontSize) ** 2, el);
        if (parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none') {
          add(cs.borderTopColor, rect.width * parseFloat(cs.borderTopWidth), el);
        }
      }
      const isStatus = (f) => (p.status_hues || []).some((h) => hueGap(h, f.h) <= 20)
        && f.weight / area < p.status_max_share;
      const ranked = families.filter((f) => f.weight / area >= p.min_share || f.count >= 3)
        .sort((a, b) => b.weight - a.weight);
      const accents = ranked.filter((f) => !isStatus(f));
      const used = accents.length ? accents : ranked.slice(0, 1);
      let primaryOff = false;
      const primary = visible.find((el) => isButtonLike(el) && firstViewport(el)
        && !el.closest('nav'));
      if (primary && used.length) {
        const o = oklch(parseColour(style(primary).backgroundColor));
        primaryOff = o.c >= p.min_chroma && hueGap(o.h, used[0].h) > p.hue_gap;
      }
      return { passed: used.length <= 1 && !primaryOff, applies: true,
        detail: { families: used.map((f) => `${Math.round(f.h)}deg ${f.sample}`), primary_off_accent: primaryOff } };
    },

    'ramp-lightness'(p) {
      const root = style(document.documentElement);
      const ramps = new Map();
      for (let i = 0; i < root.length; i += 1) {
        const name = root[i];
        const match = name.match(/^--(.+?)-(\d{2,3})$/);
        if (!match) continue;
        const value = root.getPropertyValue(name).trim();
        const c = parseColour(value);
        if (c.a < 1 || !/^(#|rgb|hsl|oklch|oklab|lab|lch|color)/i.test(value)) continue;
        if (!ramps.has(match[1])) ramps.set(match[1], new Map());
        ramps.get(match[1]).set(match[2], oklch(c));
      }
      const failing = [];
      const names = Array.from(ramps.keys()).filter((n) => ramps.get(n).size >= 3);
      const steps = new Set(names.flatMap((n) => Array.from(ramps.get(n).keys())));
      for (const step of steps) {
        const values = names.filter((n) => ramps.get(n).has(step))
          .map((n) => [n, ramps.get(n).get(step).l]);
        if (values.length < 2) continue;
        const ls = values.map(([, l]) => l);
        if (Math.max(...ls) - Math.min(...ls) > p.tolerance) {
          failing.push(`step ${step}: ` + values.map(([n, l]) => `${n} ${l.toFixed(3)}`).join(', '));
        }
      }
      return { passed: failing.length === 0, applies: names.length >= 2,
        detail: { ramps: names, sample: sample(failing) } };
    },

    'tinted-greys'(p) {
      let pure = 0;
      let greys = 0;
      const seen = new Set();
      for (const el of visible) {
        const cs = style(el);
        const candidates = [cs.backgroundColor];
        if (ownText(el)) candidates.push(cs.color);
        for (const text of candidates) {
          const c = parseColour(text);
          if (c.a < 0.9 || seen.has(text)) continue;
          seen.add(text);
          const o = oklch(c);
          if (o.c >= 0.03 || o.l < 0.08 || o.l > 0.985) continue;
          greys += 1;
          if (o.c < 0.004) pure += 1;
        }
      }
      return { passed: greys === 0 || pure / greys <= p.max_pure_share, applies: greys > 0,
        detail: { greys, pure } };
    },

    'black-on-tint'(p) {
      const failing = [];
      for (const el of textEls()) {
        const c = parseColour(style(el).color);
        if (c.r !== 0 || c.g !== 0 || c.b !== 0 || c.a < 0.99) continue;
        const back = oklch(effectiveBackground(el).colour);
        if (back.c >= p.min_background_chroma) failing.push(describe(el));
      }
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'palette-pairs'(p) {
      const background = oklch(effectiveBackground(document.body).colour);
      const accents = new Map();
      for (const el of visible) {
        const cs = style(el);
        const rect = el.getBoundingClientRect();
        for (const [text, weight] of [[cs.backgroundColor, rect.width * rect.height],
          [cs.color, ownText(el).length * 100]]) {
          const c = parseColour(text);
          if (c.a < 0.5) continue;
          const o = oklch(c);
          if (o.c < 0.08) continue;
          const key = Math.round(o.h / 15);
          const entry = accents.get(key) || { o, weight: 0 };
          entry.weight += weight;
          accents.set(key, entry);
        }
      }
      const accent = Array.from(accents.values()).sort((a, b) => b.weight - a.weight)[0];
      const match = (o, range) => inRange(o.l, range.l) && inRange(o.c, range.c) && hueIn(o.h, range.h);
      const hits = accent ? (p.pairs || []).filter((pair) => match(background, pair.background)
        && match(accent.o, pair.accent)).map((pair) => pair.name) : [];
      return { passed: hits.length === 0, applies: true,
        detail: { pairs: hits, background: [background.l, background.c, background.h].map((v) => +v.toFixed(3)) } };
    },

    'radial-washes'(p) {
      const failing = [];
      for (const el of all) {
        for (const pseudo of [null, '::before', '::after']) {
          const cs = style(el, pseudo);
          if (pseudo && (cs.content === 'none' || cs.content === 'normal')) continue;
          if (cs.display === 'none') continue;
          const image = cs.backgroundImage || '';
          if (image.includes('radial-gradient')) {
            const colours = image.match(/(rgba?|oklch|oklab|color|hsla?)\([^)]*\)|#[0-9a-f]{3,8}/gi) || [];
            const chromatic = colours.some((t) => oklch(parseColour(t)).c >= p.min_chroma && parseColour(t).a > 0.05);
            const fades = colours.some((t) => parseColour(t).a < 0.05) || /transparent/.test(image);
            if (chromatic && fades) failing.push(`radial wash on ${describe(el)}${pseudo || ''}`);
          }
          const blur = (cs.filter || '').match(/blur\(([\d.]+)px\)/);
          if (blur && parseFloat(blur[1]) >= p.min_blur) {
            const fill = parseColour(cs.backgroundColor);
            if (fill.a > 0.05 && oklch(fill).c >= p.min_chroma) failing.push(`blurred blob ${describe(el)}${pseudo || ''}`);
          }
        }
      }
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'quiet-borders'(p) {
      let measured = 0;
      const loud = [];
      for (const el of visible) {
        if (el.matches(FIELDS) || el.matches(BUTTONS) || isButtonLike(el)) continue;
        // A choice is often drawn as a box around its label. The label is that
        // control's face, as is what it holds, when it holds the control or
        // presses a choice.
        if (el.closest('[role="radio"], [role="checkbox"], [role="switch"]')) continue;
        const label = el.closest('label');
        if (label && label.control && (label.contains(label.control)
          || label.control.matches('[type="radio"], [type="checkbox"]'))) continue;
        const cs = style(el);
        const width = parseFloat(cs.borderTopWidth) || parseFloat(cs.borderBottomWidth)
          || parseFloat(cs.borderLeftWidth);
        if (!width || width > 2 || el.getBoundingClientRect().width < 40) continue;
        const sideColour = parseFloat(cs.borderTopWidth) ? cs.borderTopColor
          : parseFloat(cs.borderBottomWidth) ? cs.borderBottomColor : cs.borderLeftColor;
        const around = effectiveBackground(el).colour;
        const line = blend(parseColour(sideColour), around);
        measured += 1;
        if (contrast(line, around) > p.max_contrast || oklch(line).c > p.max_chroma) loud.push(describe(el));
      }
      return { passed: measured === 0 || loud.length / measured <= p.max_share, applies: measured > 0,
        detail: { measured, loud: loud.length, sample: sample(loud) } };
    },

    'line-height'(p) {
      const failing = [];
      let measured = 0;
      for (const el of textEls()) {
        const cs = style(el);
        const size = parseFloat(cs.fontSize);
        let ratio = parseFloat(cs.lineHeight) / size;
        if (Number.isNaN(ratio)) ratio = 1.2;
        const heading = /^H[1-3]$/.test(el.tagName);
        const body = el.matches('p, li, dd, blockquote') && size < 20;
        if (!heading && !body) continue;
        measured += 1;
        if (!inRange(ratio, heading ? p.heading : p.body)) failing.push(`${describe(el)} at ${ratio.toFixed(2)}`);
      }
      return { passed: measured === 0 || failing.length / measured <= p.max_share, applies: measured > 0,
        detail: { measured, failing: failing.length, sample: sample(failing) } };
    },

    'line-length'(p) {
      const failing = [];
      let measured = 0;
      for (const el of visible.filter((e) => e.matches('p, li, dd, blockquote'))) {
        // Running prose only: a task row or a card in a list is not a line
        // of text, and a short caption wraps where its column ends.
        if (visibleText(el).length < p.min_chars) continue;
        if (Array.from(el.children).some((c) => !style(c).display.startsWith('inline'))) continue;
        const lines = textLines(el);
        if (lines < 2) continue;
        const perLine = visibleText(el).length / lines;
        measured += 1;
        if (!inRange(perLine, p.range)) failing.push(`${describe(el)} at ${Math.round(perLine)}`);
      }
      return { passed: measured === 0 || failing.length / measured <= p.max_share, applies: measured > 0,
        detail: { measured, failing: failing.length, sample: sample(failing) } };
    },

    'caps-tracking'(p) {
      const failing = [];
      let measured = 0;
      for (const el of textEls()) {
        const cs = style(el);
        const text = ownText(el);
        const capsByStyle = cs.textTransform === 'uppercase';
        const letters = text.replace(/[^A-Za-z]/g, '');
        const capsByText = letters.length >= 4 && letters === letters.toUpperCase();
        if (!capsByStyle && !capsByText) continue;
        measured += 1;
        const em = (parseFloat(cs.letterSpacing) || 0) / parseFloat(cs.fontSize);
        if (!inRange(em, p.range)) failing.push(`${describe(el)} at ${em.toFixed(3)}em`);
      }
      return { passed: failing.length === 0, applies: measured > 0,
        detail: { measured, failing: failing.length, sample: sample(failing) } };
    },

    'type-scale'(p) {
      const bySize = new Map();
      const running = new Map();
      const add = (sizes, size, el) => sizes.set(size, (sizes.get(size) || 0) + ownText(el).length);
      for (const el of textEls()) {
        const size = Math.round(parseFloat(style(el).fontSize) * 2) / 2;
        add(bySize, size, el);
        // Many headings or labels can outweigh the text they stand over.
        if (!el.closest(`h1, h2, h3, h4, h5, h6, [role="heading"], label, legend, ${BUTTONS}`)) {
          add(running, size, el);
        }
      }
      if (bySize.size === 0) return { passed: true, applies: false };
      const body = Array.from((running.size ? running : bySize).entries())
        .sort((a, b) => b[1] - a[1])[0][0];
      const headings = visible.filter((el) => /^H[1-3]$/.test(el.tagName))
        .map((el) => parseFloat(style(el).fontSize));
      const smallest = headings.length ? Math.min(...headings) : null;
      const ratioOk = smallest === null || smallest / body >= p.min_ratio;
      return { passed: ratioOk && bySize.size <= p.max_sizes, applies: true,
        detail: { body, smallest_heading: smallest, sizes: Array.from(bySize.keys()).sort((a, b) => a - b) } };
    },

    'tabular-figures'() {
      const failing = [];
      const cells = visible.filter((el) => el.matches('td, th, [role="cell"], [role="gridcell"]')
        && /\d/.test(visibleText(el)) && /^[\s$€£¥%+\-−–.,:\d()/]+$/.test(visibleText(el)));
      for (const el of cells) {
        const cs = style(el);
        const tabular = cs.fontVariantNumeric.includes('tabular-nums') || /"tnum"/.test(cs.fontFeatureSettings);
        const right = cs.textAlign === 'right' || cs.textAlign === 'end';
        if (!tabular || !right) failing.push(describe(el));
      }
      return { passed: failing.length === 0, applies: cells.length > 0,
        detail: { cells: cells.length, failing: failing.length, sample: sample(failing) } };
    },

    'sentence-case'(p) {
      const MINOR = /^(a|an|the|and|or|of|to|in|on|for|with|by|at|from|as|is)$/i;
      // notes.md or README.md, and not a name with a dot, such as Next.js.
      const FILE = /^([a-z_][\w./-]*|[A-Z][A-Z0-9_-]+)\.[a-z][a-z0-9]{1,4}$/;
      const failing = [];
      const els = visible.filter((el) => el.matches('h1, h2, h3, h4, h5, h6, label, button, [role="button"], th, legend'));
      for (const el of els) {
        const words = wordsOf(visibleText(el)).filter((w) => /^[A-Za-z]/.test(w));
        // A file's name in front is a label of its own, beside the one to read.
        if (words.length && FILE.test(words[0])) words.shift();
        if (words.length < 3) continue;
        const letters = words.join('');
        if (letters === letters.toUpperCase()) continue;
        const later = words.slice(1).filter((w) => !MINOR.test(w));
        if (later.length >= 2 && later.every((w) => /^[A-Z]/.test(w))) failing.push(describe(el));
      }
      return { passed: failing.length < p.min_hits, applies: els.length > 0,
        detail: { failing: failing.length, sample: sample(failing) } };
    },

    'no-orphans'() {
      const failing = [];
      for (const el of visible.filter((e) => e.matches('p'))) {
        if (lineCount(el) < 2) continue;
        const cs = style(el);
        const wrap = cs.textWrapStyle || cs.textWrap || '';
        if (/pretty|balance/.test(wrap)) continue;
        const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        const nodes = [];
        while (walker.nextNode()) if (walker.currentNode.textContent.trim()) nodes.push(walker.currentNode);
        const last = nodes[nodes.length - 1];
        if (!last) continue;
        const text = last.textContent.replace(/\s+$/, '');
        const lastStart = text.search(/\S+$/);
        const prevMatch = text.slice(0, lastStart).match(/(\S+)\s+$/);
        if (lastStart < 0 || !prevMatch) continue;
        const range = document.createRange();
        range.setStart(last, lastStart);
        range.setEnd(last, text.length);
        const lastTop = range.getBoundingClientRect().top;
        range.setStart(last, prevMatch.index);
        range.setEnd(last, prevMatch.index + prevMatch[1].length);
        const prevTop = range.getBoundingClientRect().top;
        if (lastTop - prevTop > 2) failing.push(describe(el));
      }
      return { passed: failing.length === 0, applies: true, detail: { failing: failing.length, sample: sample(failing) } };
    },

    'centred-text'(p) {
      const failing = visible.filter((el) => el.matches('p, li, dd, blockquote, div')
        && ownText(el).length > 0 && style(el).textAlign === 'center'
        && lineCount(el) > p.max_lines).map(describe);
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'spacing-scale'(p) {
      let measured = 0;
      const off = [];
      const props = ['paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft',
        'marginTop', 'marginBottom', 'rowGap', 'columnGap'];
      for (const el of visible) {
        const cs = style(el);
        for (const prop of props) {
          const value = parseFloat(cs[prop]);
          if (!value || Number.isNaN(value) || value <= 2) continue;
          measured += 1;
          const rest = value % p.step;
          if (Math.min(rest, p.step - rest) > 0.5) off.push(`${prop} ${value}px on ${describe(el)}`);
        }
      }
      return { passed: measured === 0 || off.length / measured <= p.max_share, applies: measured > 0,
        detail: { measured, off: off.length, sample: sample(off) } };
    },

    'heading-spacing'(p) {
      const failing = [];
      // Where an element starts or ends to the eye: at an edge it draws, else
      // at its first or last visible content, so space made with padding
      // counts as space.
      const seenEdge = (el, side) => {
        const cs = style(el);
        const edge = side[0].toUpperCase() + side.slice(1);
        const fill = parseColour(cs.backgroundColor).a > 0.05
          && contrast(effectiveBackground(el).colour,
            effectiveBackground(el.parentElement || el).colour) > 1.04;
        if (fill || cs.backgroundImage !== 'none' || cs.boxShadow !== 'none'
          || (parseFloat(cs[`border${edge}Width`]) > 0
            && parseColour(cs[`border${edge}Color`]).a > 0.05)
          || el.matches('img, svg, canvas, video, iframe, input, select, textarea')) {
          return el.getBoundingClientRect()[side];
        }
        const edges = [];
        for (const node of el.childNodes) {
          if (node.nodeType === 1 && isVisible(node)) edges.push(seenEdge(node, side));
          if (node.nodeType !== 3 || !node.textContent.trim()) continue;
          const range = document.createRange();
          range.selectNodeContents(node);
          edges.push(range.getBoundingClientRect()[side]);
        }
        if (!edges.length) return el.getBoundingClientRect()[side];
        return side === 'top' ? Math.min(...edges) : Math.max(...edges);
      };
      let measured = 0;
      for (const el of visible.filter((e) => e.matches('h2, h3, h4'))) {
        // A heading is often the first thing in its section or the only thing
        // in its header, so its neighbour may sit beside an element around it.
        const neighbour = (side) => {
          for (let node = el; node && node !== document.body; node = node.parentElement) {
            let found = node[side];
            while (found && !isVisible(found)) found = found[side];
            if (found) return found;
          }
          return null;
        };
        const prev = neighbour('previousElementSibling');
        const next = neighbour('nextElementSibling');
        if (!prev || !next) continue;
        const above = seenEdge(el, 'top') - seenEdge(prev, 'bottom');
        const below = seenEdge(next, 'top') - seenEdge(el, 'bottom');
        if (above < 0 || below < 0) continue;
        measured += 1;
        if (above <= below) failing.push(`${describe(el)} ${Math.round(above)} above, ${Math.round(below)} below`);
      }
      return { passed: measured === 0 || failing.length / measured <= p.max_share, applies: measured > 0,
        detail: { measured, failing: failing.length, sample: sample(failing) } };
    },

    'nested-cards'(p) {
      const cards = visible.filter(isCard);
      const nested = cards.filter((card) => {
        for (let node = card.parentElement; node && node !== document.body; node = node.parentElement) {
          if (cards.includes(node)) return true;
        }
        return false;
      }).map(describe);
      const blocks = sections.length ? sections : Array.from(document.querySelectorAll('main > *, body > *'));
      const carded = blocks.filter((b) => isVisible(b) && cards.some((c) => b.contains(c)));
      const share = blocks.length ? carded.length / blocks.length : 0;
      return { passed: nested.length === 0 && share <= p.max_carded_share, applies: true,
        detail: { cards: cards.length, nested: sample(nested), carded_share: +share.toFixed(2) } };
    },

    'hero-actions'(p) {
      const actions = visible.filter((el) => hero && hero.contains(el) && isButtonLike(el)
        && firstViewport(el)
        && !el.closest('nav, [role="navigation"], form, li, table, [role="list"], [role="grid"]'));
      return { passed: actions.length <= p.max, applies: !!hero,
        detail: { actions: actions.map(describe) } };
    },

    'dead-bands'(p) {
      const drawn = (el) => {
        const cs = style(el);
        return cs.backgroundImage !== 'none' || parseColour(cs.backgroundColor).a > 0.05
          || parseFloat(cs.borderTopWidth) > 0;
      };
      const widestGap = (boxes, top, bottom) => {
        let cursor = top;
        let widest = 0;
        for (const b of boxes.filter((one) => one.bottom > top && one.top < bottom)
          .sort((one, two) => one.top - two.top)) {
          widest = Math.max(widest, b.top - cursor);
          cursor = Math.max(cursor, b.bottom);
        }
        return Math.max(widest, bottom - cursor);
      };
      // Held at the top of the window as it scrolls. An ancestor that hides or
      // scrolls what overflows it holds the part in itself instead.
      const holds = (el) => {
        if (style(el).position !== 'sticky' || style(el).top === 'auto') return false;
        for (let up = el.parentElement; up && up !== document.body; up = up.parentElement) {
          if (/hidden|auto|scroll/.test(style(up).overflowY)) return false;
        }
        return true;
      };
      const failing = [];
      const blocks = Array.from(document.querySelectorAll('section, main > *, footer'))
        .filter((el) => isVisible(el) && el.getBoundingClientRect().height >= p.min_height);
      for (const block of blocks) {
        const box = pageBox(block);
        const own = Array.from(block.querySelectorAll('*'))
          .filter((el) => isVisible(el) && (ownText(el)
            || el.matches('img, svg, canvas, video, input, button, iframe, picture')
            || (el.children.length === 0 && drawn(el))))
          .map(pageBox).filter((b) => b.height > 0);
        // A drawing laid over the page can belong to this block: it starts and
        // ends inside it, and is wide enough to fill a band.
        const laid = Array.from(drawings.entries()).filter(([el, b]) => !block.contains(el)
          && b.top >= box.top && b.bottom <= box.bottom
          && Math.min(b.right, box.right) - Math.max(b.left, box.left) >= box.width / 10)
          .map(([, b]) => b);
        // A tall part held in the window goes with the person to the end of its
        // parent, so the height it travels is not empty, unless the part is. A
        // bar or a side column that stays leaves the rest of the screen as it was.
        const travelled = Array.from(block.querySelectorAll('*'))
          .filter((el) => holds(el) && isVisible(el)
            && el.offsetHeight >= VH * 0.65 && el.offsetWidth >= box.width / 3)
          .map((el) => [pageBox(el), pageBox(el.parentElement)])
          .filter(([part]) => widestGap(own, part.top, part.bottom)
            <= part.height * p.max_gap_share)
          .map(([part, parent]) => ({ top: part.bottom, bottom: parent.bottom }));
        const widest = widestGap(own.concat(laid, travelled),
          box.top + parseFloat(style(block).paddingTop),
          box.bottom - parseFloat(style(block).paddingBottom));
        if (own.length && widest / box.height > p.max_gap_share) {
          failing.push(`${describe(block)} gap ${Math.round(widest)}px of ${Math.round(box.height)}px`);
        }
      }
      return { passed: failing.length === 0, applies: blocks.length > 0, detail: { sample: sample(failing) } };
    },

    'generic-labels'(p) {
      const words = (p.labels || []).map((w) => w.toLowerCase());
      const failing = visible.filter((el) => el.matches(BUTTONS) || isButtonLike(el))
        .filter((el) => words.includes((visibleText(el) || el.value || '').toLowerCase().replace(/[.!]$/, '')))
        .map(describe);
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'row-actions'(p) {
      const universal = (p.universal || []).map((w) => w.toLowerCase());
      // A logo that links home is the site's name drawn, not an icon to decode:
      // its accessible name says more than "home".
      const isLogo = (el) => {
        if (!el.matches('a[href]') || !el.closest('header, nav, footer, [role="banner"]')) return false;
        const image = el.querySelector('img[alt]');
        const title = el.querySelector('svg title');
        const name = el.getAttribute('aria-label') || el.getAttribute('title')
          || (image && image.alt) || (title && title.textContent) || '';
        const home = /\bhome\b/i.test(name)
          || /^(\/|\.\/?|(\.?\/)?index\.html?|#|#top)$/i.test(el.getAttribute('href'));
        return home && /[a-z]/i.test(name.replace(/\b(go|back|to|the|home|page|homepage|start)\b/gi, ''));
      };
      const iconOnly = visible.filter((el) => el.matches(BUTTONS + ', a[href]') && !visibleText(el)
        && el.querySelector('svg, img, i, span') && !isLogo(el))
        .filter((el) => !universal.includes((el.getAttribute('aria-label') || el.getAttribute('title') || '').toLowerCase()))
        .map((el) => `${el.tagName.toLowerCase()} [${el.getAttribute('aria-label') || 'no label'}]`);
      const crowded = Array.from(document.querySelectorAll('tr, [role="row"], li'))
        .filter((row) => isVisible(row))
        .filter((row) => Array.from(row.querySelectorAll(BUTTONS)).filter(isVisible).length > p.max_per_row)
        .map(describe);
      return { passed: iconOnly.length === 0 && crowded.length === 0, applies: true,
        detail: { icon_only: sample(iconOnly), crowded_rows: sample(crowded) } };
    },

    'badge-clutter'(p) {
      const failing = [];
      const words = (p.words || []).map((w) => w.toLowerCase());
      for (const el of visible) {
        const rect = el.getBoundingClientRect();
        const text = visibleText(el).toLowerCase();
        const pill = rect.height <= 28 && parseFloat(style(el).borderTopLeftRadius) >= rect.height / 3;
        if (pill && (words.includes(text) || /^v\d+(\.\d+)*$/.test(text))) failing.push(`badge ${describe(el)}`);
        const cs = style(el);
        if (rect.width <= 14 && rect.height <= 14 && cs.animationName !== 'none'
          && cs.animationIterationCount === 'infinite') {
          const o = oklch(parseColour(cs.backgroundColor));
          if (o.c > 0.08 && hueIn(o.h, [120, 165])) failing.push('pulsing green dot');
        }
      }
      const text = document.body.innerText || '';
      for (const glyph of p.glyphs || []) if (text.includes(glyph)) failing.push(`glyph ${glyph}`);
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'border-and-shadow'(p) {
      const failing = [];
      const parents = new Set(visible.filter(isCard).map((c) => c.parentElement));
      for (const parent of parents) {
        const cards = Array.from(parent.children).filter((c) => isVisible(c) && isCard(c));
        if (cards.length < p.min_cards) continue;
        const both = cards.every((c) => {
          const cs = style(c);
          const border = parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none';
          const blurs = (cs.boxShadow.match(/(-?[\d.]+)px\s+(-?[\d.]+)px\s+([\d.]+)px/g) || [])
            .map((s) => parseFloat(s.split(/\s+/)[2]));
          return border && blurs.some((b) => b >= p.min_blur);
        });
        if (both) failing.push(`${cards.length} cards in ${describe(parent)}`);
      }
      return { passed: failing.length === 0, applies: parents.size > 0, detail: { sample: sample(failing) } };
    },

    'trailing-arrows'(p) {
      const glyphs = p.glyphs || [];
      const actions = visible.filter((el) => (el.matches('a[href]') || el.matches(BUTTONS)) && visibleText(el));
      const arrowed = actions.filter((el) => glyphs.some((g) => visibleText(el).endsWith(g)));
      const share = actions.length ? arrowed.length / actions.length : 0;
      return { passed: arrowed.length < p.min_count || share <= p.max_share, applies: actions.length > 0,
        detail: { arrowed: arrowed.length, actions: actions.length } };
    },

    'scroll-reveals'(p) {
      const share = sections.length ? revealed.length / sections.length : 0;
      return { passed: revealed.length <= p.max || share <= (p.max_share || 0),
        applies: sections.length > 0,
        detail: { revealed: revealed.length, below_fold_sections: sections.length } };
    },

    // A transition answers the person, so each is held to max_ms. A finite
    // animation may run longer in up to max_moments parts of the page.
    'durations'(p) {
      const failing = new Set();
      const moments = new Map();
      for (const el of all) {
        const cs = style(el);
        const transitions = durationsMs(cs.transitionDuration);
        const animations = cs.animationIterationCount.split(',').some((n) => n.trim() === 'infinite')
          || !isRendered(el) ? [] : (cs.animationName !== 'none' ? durationsMs(cs.animationDuration) : []);
        const slowest = Math.max(0, ...transitions);
        if (slowest > p.max_ms) failing.add(`${slowest}ms on ${describe(el)}`);
        const longest = Math.max(0, ...animations);
        if (longest > p.max_ms) {
          const part = el.closest('main > *, body > *:not(main)') || el;
          if (!moments.has(part)) moments.set(part, `${longest}ms on ${describe(el)}`);
        }
      }
      if (moments.size > (p.max_moments || 0)) {
        for (const moment of moments.values()) failing.add(moment);
      }
      const list = Array.from(failing);
      return { passed: list.length === 0, applies: true, detail: { failing: list.length, sample: sample(list) } };
    },

    // A menu may soften its opening for as long as the language allows, which is
    // not at all by default. A delay counts, since the person waits through it.
    'instant-menus'(p) {
      const longest = (durations, delays) => Math.max(0, ...durationsMs(durations))
        + Math.max(0, ...durationsMs(delays));
      const menus = all.filter((el) => el.matches('[role="menu"], [role="listbox"], [popover], [class*="dropdown" i], [class*="menu" i]:not(body)')
        && !el.matches('nav, header, ul[class*="menu" i] > li'));
      const failing = menus.filter((el) => {
        const cs = style(el);
        const animated = cs.animationName !== 'none';
        return longest(cs.transitionDuration, cs.transitionDelay) > (p.max_ms || 0)
          || (animated && (!p.max_ms || cs.animationIterationCount.includes('infinite')
            || longest(cs.animationDuration, cs.animationDelay) > p.max_ms));
      }).map(describe);
      return { passed: failing.length === 0, applies: menus.length > 0, detail: { sample: sample(failing) } };
    },

    'easing'() {
      const failing = new Set();
      const overshoots = (text) => (text.match(/cubic-bezier\(([^)]*)\)/g) || []).some((fn) => {
        const [, y1, , y2] = fn.slice(13, -1).split(',').map(parseFloat);
        return y1 < 0 || y1 > 1 || y2 < 0 || y2 > 1;
      }) || /linear\([^)]*-|linear\([^)]*1\.[0-9]*[1-9]/.test(text);
      for (const el of all) {
        const cs = style(el);
        if (overshoots(cs.transitionTimingFunction) || overshoots(cs.animationTimingFunction)) {
          failing.add(describe(el));
        }
      }
      for (const { rule } of RULES) {
        if (rule.style && overshoots(rule.style.cssText)) failing.add(rule.selectorText || 'a rule');
      }
      const list = Array.from(failing);
      return { passed: list.length === 0, applies: true, detail: { sample: sample(list) } };
    },

    'looping-decoration'() {
      const failing = all.filter((el) => {
        const cs = style(el);
        return cs.animationName !== 'none' && cs.animationIterationCount.includes('infinite')
          && cs.animationPlayState !== 'paused' && isRendered(el)
          && !el.closest('[role="progressbar"], [role="status"], [aria-busy="true"], [aria-live]');
      }).map(describe);
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'parallax'() {
      const pinned = (el) => {
        for (let node = el; node && node !== document.body; node = node.parentElement) {
          if (/fixed|sticky/.test(style(node).position)) return true;
        }
        return false;
      };
      const failing = [];
      for (const el of all) {
        if (atMid.has(el) && atLower.has(el) && atMid.get(el) !== atLower.get(el)
          && !pinned(el)) failing.push(describe(el));
        const cs = style(el);
        if (cs.backgroundAttachment.includes('fixed') && cs.backgroundImage !== 'none') failing.push(`fixed background ${describe(el)}`);
        if (cs.animationTimeline && /scroll|view/.test(cs.animationTimeline)) failing.push(`scroll timeline ${describe(el)}`);
      }
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'hover-shift'() {
      const LAYOUT = /^(width|height|min-|max-|margin|padding|top|left|right|bottom|inset|border-(top-|right-|bottom-|left-)?width|font-size|line-height|letter-spacing)/;
      const failing = [];
      // A mark drawn on hover, such as a line under a link: a pseudo-element out
      // of the flow, which moves nothing around it.
      const isMark = (rule) => rule.selectorText.split(/,(?![^(]*\))/).every((part) => {
        const [, host, pseudo] = part.trim().match(/^(.*?)(::?(?:before|after))$/) || [];
        if (!pseudo) return false;
        const free = (position) => /absolute|fixed/.test(position);
        if (free(rule.style.position)) return true;
        const hosts = document.querySelectorAll(
          host.replace(/:hover/g, ':not(html)').replace(/(^|[\s>+~])$/, '$1*'));
        return hosts.length > 0 && Array.from(hosts)
          .every((el) => free(style(el, pseudo.replace(/^::?/, '::')).position));
      });
      for (const { rule } of RULES) {
        if (!rule.selectorText || !rule.selectorText.includes(':hover') || !rule.style) continue;
        const s = rule.style;
        const mark = isMark(rule);
        // A mark may be drawn out along one axis; one that grows whole is a scale.
        const scale = (/scale/.test(s.transform || '') && !(mark && /scale[XY]\(/.test(s.transform)))
          || (s.scale && s.scale !== 'none');
        let layout = false;
        for (let i = 0; i < s.length; i += 1) if (!mark && LAYOUT.test(s[i])) layout = true;
        if (scale || layout) failing.push(`${rule.selectorText}${scale ? ' scales' : ''}${layout ? ' moves layout' : ''}`);
      }
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'word-list'(p) {
      const text = (document.body.innerText || '').toLowerCase();
      const found = (p.words || []).filter((w) => new RegExp(`\\b${w.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`).test(text));
      return { passed: found.length === 0, applies: true, detail: { found } };
    },

    'proof-figures'() {
      const text = document.body.innerText || '';
      const patterns = [
        /\btrusted by\b[^.\n]{0,60}/i,
        /\b\d[\d,.]*\s*[km]?\+\s*[a-z]+/i,
        /\b\d(\.\d)?\s*(\/\s*5|out of 5|stars?)\b/i,
        /★{4,}/,
        /\b\d{1,3}(\.\d+)?\s*%\s+(faster|more|less|fewer|increase|reduction|of teams)/i,
      ];
      const found = patterns.map((re) => (text.match(re) || [null])[0]).filter(Boolean);
      return { passed: found.length === 0, applies: true, detail: { found } };
    },

    'exclamations'(p) {
      const failing = [];
      for (const el of textEls()) {
        if (ownText(el).includes('!')) failing.push(`"!" in ${describe(el)}`);
      }
      const greetings = (p.greetings || []).map((g) => g.toLowerCase());
      for (const el of visible.filter((e) => /^H[1-3]$/.test(e.tagName))) {
        const first = (wordsOf(visibleText(el))[0] || '').toLowerCase().replace(/[^a-z]/g, '');
        if (greetings.includes(first)) failing.push(`greeting ${describe(el)}`);
      }
      const cadence = (document.body.innerText || '').match(/\b[A-Z][\w ]{0,30}\.\s+No [\w ]{1,30}\./);
      if (cadence) failing.push(`cadence "${cadence[0]}"`);
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'dash-density'(p) {
      const text = document.body.innerText || '';
      const dashes = (text.match(/—/g) || []).length;
      const dense = dashes >= p.max_em_dashes
        || (dashes >= p.min_em_dashes && text.length / dashes < p.chars_per_dash);
      const chains = textEls().filter((el) => (ownText(el).match(/ [·•|] /g) || []).length >= 2).map(describe);
      return { passed: !dense && chains.length <= p.max_interpunct_chains, applies: true,
        detail: { em_dashes: dashes, chars: text.length, chains: sample(chains) } };
    },

    'decorative-patterns'() {
      const failing = [];
      for (const el of all) {
        for (const pseudo of [null, '::before', '::after']) {
          const cs = style(el, pseudo);
          if (cs.display === 'none') continue;
          const image = cs.backgroundImage || '';
          if (/repeating-(linear|radial|conic)-gradient/.test(image)) failing.push(`repeating gradient ${describe(el)}${pseudo || ''}`);
          else if (/gradient/.test(image) && cs.display !== 'inline'
            && !cs.backgroundRepeat.split(',').every((r) => r.trim() === 'no-repeat')) {
            const sizes = (cs.backgroundSize || '').match(/[\d.]+px/g) || [];
            if (sizes.length && sizes.every((s) => parseFloat(s) <= 80)) failing.push(`tiled gradient ${describe(el)}${pseudo || ''}`);
          }
        }
      }
      if (document.querySelector('feTurbulence')) failing.push('noise filter (feTurbulence)');
      return { passed: failing.length === 0, applies: true, detail: { sample: sample(failing) } };
    },

    'primitive-hero'(p) {
      if (!hero) return { passed: true, applies: false };
      const failing = [];
      for (const svg of hero.querySelectorAll('svg')) {
        const rect = svg.getBoundingClientRect();
        if (rect.width * rect.height < VW * VH * p.min_area_share) continue;
        const shapes = svg.querySelectorAll('circle, rect, ellipse, line, polyline, polygon').length;
        if (shapes >= p.min_shapes) failing.push(`svg with ${shapes} primitive shapes`);
      }
      const blobs = Array.from(hero.querySelectorAll('div, span')).filter((el) => {
        const cs = style(el);
        return cs.position === 'absolute' && !visibleText(el) && el.children.length === 0
          && (parseColour(cs.backgroundColor).a > 0.05 || cs.backgroundImage !== 'none');
      });
      if (blobs.length >= p.min_shapes) failing.push(`${blobs.length} empty positioned shapes`);
      return { passed: failing.length === 0, applies: true, detail: { sample: failing } };
    },

    'shadow-layers'(p) {
      const failing = [];
      for (const el of visible) {
        const cs = style(el);
        if (!cs.boxShadow || cs.boxShadow === 'none') continue;
        const layers = cs.boxShadow.split(/,(?![^(]*\))/);
        let bad = '';
        for (const layer of layers) {
          const colourText = (layer.match(/(rgba?|oklch|oklab|color|hsla?)\([^)]*\)|#[0-9a-f]{3,8}/i) || ['rgba(0,0,0,0)'])[0];
          const colour = parseColour(colourText);
          const nums = (layer.replace(colourText, '').match(/-?[\d.]+px/g) || []).map(parseFloat);
          // No blur: a focus ring, a selected edge or a drawn underline.
          if (colour.a === 0 || nums.length < 3 || nums[2] === 0) continue;
          if (oklch(colour).c > p.max_chroma) bad = 'coloured shadow';
          else if (colour.a > p.max_alpha) bad = `shadow alpha ${colour.a.toFixed(2)}`;
          else if (layers.length === 1 && (nums[2] || 0) >= p.single_max_blur) bad = `one ${nums[2]}px blur layer`;
        }
        if (bad) failing.push(`${bad} on ${describe(el)}`);
      }
      return { passed: failing.length === 0, applies: true, detail: { failing: failing.length, sample: sample(failing) } };
    },
  };

  const results = {};
  for (const item of config.rules) {
    const probe = PROBES[item.probe];
    if (!probe) {
      results[item.id] = { error: `no probe named ${item.probe}` };
      continue;
    }
    try {
      const outcome = probe(item.params || {});
      results[item.id] = { passed: !!outcome.passed, applies: outcome.applies !== false,
        detail: outcome.detail || null };
      if (outcome.unmeasured) results[item.id].unmeasured = outcome.unmeasured;
    } catch (error) {
      results[item.id] = { error: String(error && error.stack ? error.stack.split('\n')[0] : error) };
    }
  }
  return { results, viewport: `${VW}x${VH}`, reduced_motion: window.matchMedia('(prefers-reduced-motion: reduce)').matches };
}
