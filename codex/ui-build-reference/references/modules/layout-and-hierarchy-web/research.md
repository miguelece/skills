---
sources:
  - id: web-dev-lcp
    title: "Largest Contentful Paint (LCP), web.dev"
    url: https://web.dev/articles/lcp
    date: 2025-09-04
  - id: mdn-length
    title: "<length> CSS data type, MDN Web Docs"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/length
    date: 2026-07-08
findings:
  - id: lcp-counts-the-largest-visible-element
    claim: >-
      Largest Contentful Paint reports when the largest image, video poster
      or first frame, background image or block of text visible in the
      viewport rendered, and a good page reaches it in 2.5 seconds or less at
      the 75th percentile of page loads, read for mobile and desktop
      separately. CSS gradients are not candidates; in Chromium an element at
      zero opacity is excluded, and an element that moves on screen after
      rendering off it may not be reported.
    confidence: evidenced
    sources: [web-dev-lcp]
  - id: a-hero-often-holds-the-lcp-element
    claim: >-
      On a landing page the largest element in the first viewport is often
      in the hero, so the hero's image, video or headline is often what
      Largest Contentful Paint measures. This is reasoned from the metric's
      definition, not measured across pages.
    confidence: directional
    sources: [web-dev-lcp]
  - id: default-vh-is-the-large-viewport
    claim: >-
      Browsers that show and hide their toolbars have a small, a large and a
      dynamic viewport. The default vh unit equals the large one, so a 100vh
      section can hide content behind expanded toolbars; the small units,
      svh, are stable and safer in general, and the dynamic units, dvh,
      resize content while the page scrolls.
    confidence: evidenced
    sources: [mdn-length]
---

# Research: layout and hierarchy on the web

The findings above are what this module's patterns rest on. Each was written
afresh from the source it cites; the dates are each page's last update.

A pattern belongs here, rather than in `layout-and-hierarchy`, only where a
source shows it fails off the web. Both do: Largest Contentful Paint is a
metric of web pages, and viewport units are a CSS mechanism tied to the
browser's own toolbars. Their platform-neutral counterparts, a hierarchy
that leads with the main content and a layout keyed to the window's size,
are in that module.

## What the findings do not cover

- **Where landing pages' LCP elements sit** was not measured by any source
  read, which is why the hero finding is directional.
- **Per-unit browser support** for the viewport units was not checked; MDN's
  compatibility table is the place to confirm it before relying on them
  without a fallback.
- **Container queries**, which size a component by its container rather
  than the viewport, were considered and left out: sizing a component to the
  space it is given is not specific to the web, and the CSS feature is only
  its web mechanism.
