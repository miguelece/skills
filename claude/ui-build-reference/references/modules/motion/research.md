---
sources:
  - id: kowalski-dont-need
    title: "You Don't Need Animations, Emil Kowalski"
    url: https://emilkowal.ski/ui/you-dont-need-animations
    date: 2026-12-08
  - id: kowalski-great
    title: "Great Animations, Emil Kowalski"
    url: https://emilkowal.ski/ui/great-animations
    date: 2026-12-08
  - id: apple-hig-motion
    title: "Motion, Apple Human Interface Guidelines"
    url: https://developer.apple.com/design/human-interface-guidelines/motion
    date: 2026-12-08
  - id: nngroup-duration
    title: >-
      Executing UX Animations: Duration and Motion Characteristics (Page
      Laubheimer, Nielsen Norman Group)
    url: https://www.nngroup.com/articles/animation-duration/
    date: 2020-02-09
  - id: carbon-motion
    title: >-
      Motion overview, Carbon Design System (the page's source in the
      carbon-website repository)
    url: https://github.com/carbon-design-system/carbon-website/blob/main/src/pages/elements/motion/overview.mdx
    date: 2026-12-08
  - id: material-android-motion
    title: "Motion theming, Material Components for Android"
    url: https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md
    date: 2026-12-08
  - id: m3-motion-physics
    title: "Motion physics system: How it works, Material Design 3"
    url: https://m3.material.io/styles/motion/overview/how-it-works
    date: 2026-12-09
  - id: m3-motion-physics-specs
    title: "Motion physics system: Specs, Material Design 3"
    url: https://m3.material.io/styles/motion/overview/specs
    date: 2026-12-09
  - id: m3-easing-duration-tokens
    title: "Easing and duration: Tokens & specs, Material Design 3"
    url: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs
    date: 2026-12-09
  - id: m3-transition-patterns
    title: "Transitions: Transition patterns, Material Design 3"
    url: https://m3.material.io/styles/motion/transitions/transition-patterns
    date: 2026-12-09
  - id: wcag-animation-from-interactions
    title: >-
      Understanding Success Criterion 2.3.3: Animation from Interactions
      (W3C, WCAG 2.2)
    url: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
    date: 2026-12-08
  - id: mdn-prefers-reduced-motion
    title: "prefers-reduced-motion, MDN Web Docs"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
    date: 2026-12-08
  - id: web-dev-compositor
    title: >-
      Stick to compositor-only properties and manage layer count, web.dev
    url: https://web.dev/articles/stick-to-compositor-only-properties-and-manage-layer-count
    date: 2015-03-20
  - id: web-dev-lcp
    title: "Largest Contentful Paint (LCP), web.dev"
    url: https://web.dev/articles/lcp
    date: 2025-09-04
  - id: chrome-cross-document
    title: "Cross-document view transitions, Chrome for Developers"
    url: https://developer.chrome.com/docs/web-platform/view-transitions/cross-document
    date: 2024-04-14
  - id: mdn-view-transition
    title: "@view-transition, MDN Web Docs"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/@view-transition
    date: 2026-12-08
  - id: swiftui-spring
    title: "spring(duration:bounce:blendDuration:), SwiftUI, Apple Developer"
    url: https://developer.apple.com/documentation/swiftui/animation/spring(duration:bounce:blendduration:)
    date: 2026-12-08
  - id: apple-hig-accessibility
    title: "Accessibility, Apple Human Interface Guidelines"
    url: https://developer.apple.com/design/human-interface-guidelines/accessibility
    date: 2026-12-09
  - id: uikit-reduce-motion
    title: "isReduceMotionEnabled, UIAccessibility, UIKit, Apple Developer"
    url: https://developer.apple.com/documentation/uikit/uiaccessibility/isreducemotionenabled
    date: 2026-12-09
  - id: uikit-reduce-motion-notification
    title: >-
      reduceMotionStatusDidChangeNotification, UIAccessibility, UIKit, Apple
      Developer
    url: https://developer.apple.com/documentation/uikit/uiaccessibility/reducemotionstatusdidchangenotification
    date: 2026-12-09
  - id: swiftui-reduce-motion
    title: >-
      accessibilityReduceMotion, EnvironmentValues, SwiftUI, Apple Developer
    url: https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion
    date: 2026-12-09
  - id: android-help-remove-animations
    title: "Change text & display settings, Android Accessibility Help"
    url: https://support.google.com/accessibility/android/answer/11183305
    date: 2026-12-09
  - id: android-value-animator
    title: "ValueAnimator, Android Developers reference"
    url: https://developer.android.com/reference/android/animation/ValueAnimator
    date: 2026-12-09
  - id: android-settings-disable-animations
    title: >-
      DisableAnimationsPreferenceController.java, the Android Settings app's
      source (Android Open Source Project)
    url: https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/main/src/com/android/settings/accessibility/DisableAnimationsPreferenceController.java
    date: 2026-12-09
  - id: nngroup-change-blindness
    title: >-
      Change Blindness Causes People to Ignore What Designers Expect Them to
      See (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/change-blindness/
    date: 2015-03-29
findings:
  - id: animate-less-the-more-often-it-is-seen
    claim: >-
      Each source ties motion to how often it is seen. Kowalski calls how
      often people will see an animation a key factor in whether to animate
      at all, says a hover effect used many times a day would likely be best
      with none, and says keyboard-initiated actions should never be
      animated; a launcher he opens hundreds of times a day has no
      animation, and once a tooltip is open, the next should open with no
      delay and no animation. Apple advises apps to avoid adding motion to interactions
      that occur frequently; NN/g says the more frequent the animation, the
      more subtle and shorter it should be; and Carbon asks whether average
      users notice the motion often, and if so to consider removing or
      minimising it.
    confidence: directional
    sources: [kowalski-dont-need, apple-hig-motion, nngroup-duration, carbon-motion]
  - id: rare-moments-take-expressive-motion
    claim: >-
      Carbon offers two styles of motion: productive motion, subtle and out
      of the way, for moments when people focus on a task, and expressive
      motion, vibrant and highly visible, reserved for occasional, important
      moments such as opening a new page. Kowalski requires fast animation
      unless the work is a marketing site, and keeps a delightful morph only
      for a component people will rarely use.
    confidence: evidenced
    sources: [carbon-motion, kowalski-dont-need]
  - id: reduced-motion-is-the-switch
    claim: >-
      Non-essential motion that a person's interaction sets off, such as
      parallax scrolling, can trigger vestibular reactions, among them
      dizziness, nausea and headaches, and people should be able to turn it
      off; the reduce motion feature of the operating system is one way, and
      reaches a page as the prefers-reduced-motion media feature, with the
      values no-preference and reduce. W3C's example turns a page-flipping
      transition off under that query, and MDN's tones a scaling animation
      down to a dissolve.
    confidence: strong
    sources: [wcag-animation-from-interactions, mdn-prefers-reduced-motion]
  - id: reduce-motion-on-apple-platforms
    claim: >-
      On Apple platforms the switch is the Reduce Motion accessibility
      setting. UIKit reads it through UIAccessibility.isReduceMotionEnabled
      and posts reduceMotionStatusDidChangeNotification when it changes;
      SwiftUI reads it through the accessibilityReduceMotion environment
      value. When it is on, Apple asks an app to reduce automatic and
      repetitive animations, including zooming, scaling and peripheral
      motion, and lists tightening animation springs to reduce bounce,
      tracking animations directly with people's gestures, not animating
      depth changes in z-axis layers, replacing transitions in the x-, y-
      and z-axes with fades, and not animating into and out of blurs.
      SwiftUI's page adds that the interface should then avoid large
      animations, especially those that simulate the third dimension.
    confidence: evidenced
    sources:
      - apple-hig-accessibility
      - uikit-reduce-motion
      - uikit-reduce-motion-notification
      - swiftui-reduce-motion
  - id: remove-animations-on-android
    claim: >-
      On Android the switch is Remove animations, under Settings,
      Accessibility, Color and motion, which Google's help says turns off
      animations. The Settings app's own code writes the window animation,
      transition animation and animator duration scales to 0 when it is
      turned on, and back to 1 when it is turned off. ValueAnimator's
      reference says the animator duration scale is system-wide and covers
      the start delay and duration of every Animator-based animation, and
      that at 0 such animations end immediately, so they stop with no code
      in the app. ValueAnimator.areAnimatorsEnabled() reports a scale of 0,
      for an app that wants to show a different experience when animators
      are disabled, but it is also false when Battery Saver is on, so it is
      not a signal of the accessibility setting alone;
      registerDurationScaleChangeListener follows a change to the scale.
    confidence: evidenced
    sources:
      - android-help-remove-animations
      - android-settings-disable-animations
      - android-value-animator
  - id: transform-and-opacity-stay-on-the-compositor
    claim: >-
      On the web, transform and opacity are the only two properties the
      compositor can change alone, without layout or paint, so animations
      stick to them; moving elements are promoted to their own layers, but
      sparingly, because every layer costs memory and management. Kowalski
      gives the same rule for the same reason.
    confidence: evidenced
    sources: [web-dev-compositor, kowalski-great]
  - id: lcp-ignores-hidden-and-moved-elements
    claim: >-
      Largest Contentful Paint reports when the largest image, text block or
      video visible in the viewport rendered, and a good value is 2.5
      seconds or less at the 75th percentile of page loads. Chromium-based
      browsers exclude elements with an opacity of 0, and changes to an
      element's size or position make no new candidate, so an image first
      rendered off-screen and then moved on-screen may not be reported.
    confidence: evidenced
    sources: [web-dev-lcp]
  - id: cross-document-transitions-are-opted-into
    claim: >-
      A multi-page site gets view transitions between its pages without
      script: both the current and the destination document declare
      @view-transition { navigation: auto; }, and only same-origin
      navigations without cross-origin redirects take part. In Chrome a
      navigation that takes more than four seconds skips the transition.
    confidence: strong
    sources: [chrome-cross-document, mdn-view-transition]
  - id: cross-document-transitions-are-not-baseline
    claim: >-
      MDN marks @view-transition as limited availability, not Baseline,
      because it does not work in some of the most widely used browsers.
    confidence: evidenced
    sources: [mdn-view-transition]
  - id: duration-grows-with-distance
    claim: >-
      Each source makes duration grow with the change: NN/g with how far an
      element travels and how complex the animation is, Carbon with the
      distance travelled or the size scaled, and Material with the area or
      traversal of the animation, so that transitions keep a consistent
      sense of speed. Material groups its durations the same way: short for
      small utility transitions, medium for transitions that traverse a
      medium area of the screen, and long for large expressive transitions.
    confidence: strong
    sources:
      - nngroup-duration
      - carbon-motion
      - material-android-motion
      - m3-easing-duration-tokens
  - id: interface-motion-is-measured-in-hundreds-of-milliseconds
    claim: >-
      NN/g puts most animations between 100 and 500 ms, most often 100 to
      400 ms, with 400 ms for big movements across large screens, 200 to
      300 ms for substantial screen changes such as a modal window, and
      500 ms as where animation starts to feel like a drag. Kowalski says,
      as a rule of thumb, that interface animations should generally stay
      under 300 ms. The token scales run wider: Carbon's six durations go
      from 70 ms to 700 ms, the longest for background dimming, and
      Material's sixteen from 50 ms to 1000 ms, which Material now marks as
      its legacy easing-and-duration system, no longer maintained but still
      used for its transitions.
    confidence: evidenced
    sources:
      - nngroup-duration
      - kowalski-dont-need
      - carbon-motion
      - material-android-motion
      - m3-easing-duration-tokens
      - m3-motion-physics-specs
  - id: entrances-ease-out-and-exits-ease-in
    claim: >-
      An element entering decelerates and one leaving accelerates: NN/g
      uses ease-out on entering and ease-in on leaving, Carbon has an
      entrance easing that slows to a stop and an exit easing that speeds
      up, and Material has decelerate easings for entering the screen and
      accelerate easings for exiting, in an emphasized set, decelerate
      cubic-bezier(0.05, 0.7, 0.1, 1) and accelerate cubic-bezier(0.3, 0,
      0.8, 0.15), and a standard set for simple, small or utility
      transitions, decelerate cubic-bezier(0, 0, 0, 1) and accelerate
      cubic-bezier(0.3, 0, 1, 1). NN/g adds that entering usually takes a
      little longer than leaving, such as 300 ms to appear and 200 or 250
      ms to disappear, and Carbon that an element leaving but staying
      nearby, such as a side panel, takes the standard easing.
    confidence: strong
    sources:
      - nngroup-duration
      - carbon-motion
      - material-android-motion
      - m3-easing-duration-tokens
  - id: transitions-should-be-interruptible
    claim: >-
      An animation should let the person change its state at any time while
      staying smooth; a CSS transition can be interrupted and move to a new
      value before it has finished.
    confidence: evidenced
    sources: [kowalski-great]
  - id: springs-are-set-by-pace-and-bounce
    claim: >-
      SwiftUI sets a spring by a perceptual duration, which defines its
      pace, and a bounce, where 0 is critically damped with no bounce.
      Material ships two schemes of six springs each: fast, default and
      slow speeds, chosen by size, fast for small components such as
      switches, default for motion that partly covers the screen and slow
      for full-screen motion, each as a spatial spring for movement and an
      effects spring for properties such as colour or opacity, which should
      not overshoot. On Android, its standard scheme, for utilitarian
      products, gives every spatial spring a damping ratio of 0.9; its
      expressive scheme, which it recommends for most situations, gives 0.6
      to 0.8 and overshoots where the standard scheme keeps bounce minimal;
      in both, effects springs have a damping ratio of 1. The values differ
      by device, wearable, phone or tablet, and for the web Material gives
      each spring a curve and a duration, from 150 ms for fast effects to
      650 ms (expressive) or 750 ms (standard) for slow spatial movement.
    confidence: evidenced
    sources:
      - swiftui-spring
      - material-android-motion
      - m3-motion-physics
      - m3-motion-physics-specs
  - id: feedback-lasts-about-a-tenth-of-a-second
    claim: >-
      Simple feedback, such as a checkbox or toggle switch, takes roughly
      100 ms, which feels immediate (NN/g); Carbon's micro-interactions use
      ease-out on input within 90 to 120 ms, and its fastest token, 70 ms,
      is for buttons and toggles. Apple asks for brevity and precision in
      feedback animations.
    confidence: strong
    sources: [nngroup-duration, carbon-motion, apple-hig-motion]
  - id: a-change-made-in-an-instant-is-easily-missed
    claim: >-
      NN/g says people often overlook a new detail on a screen they already
      see, most of all when it appears in an instant or after an
      interruption such as a page reload. Its examples include changes
      people set off themselves, such as a filter or a form's error. It
      advises placing the change near where they are looking, giving it
      emphasis and considering an animated transition.
    confidence: directional
    sources: [nngroup-change-blindness]
---

# Research: motion

The findings above are what this module's patterns rest on. Each was written
afresh from the source it cites, read on the date given where the source
carries no date of its own. Every page was read in its own text: the
articles and documentation as served, Apple's pages through the
documentation data their HTML loads, Carbon's page and Material's Android
theming document from their source files, the W3C page from its source in
the WCAG repository, because the live page answered an automated fetch with
a browser check, and Material Design 3's motion pages in a browser that
renders them, because they render on the client and return no text to a
fetch; the spring values on its *Specs* page were read from its token
viewer, in its standard and its expressive Android contexts. What Android's
*Remove animations* toggle changes was read from the Settings app's own
source, in the base64 text form its repository serves, because no developer
page states what the toggle writes.

## How the findings were reached

- **Frequency first.** Four sources tie motion to how often it is seen, but
  none measures it: they are practitioners' and design systems' guidance.
  The finding is held `directional`, and the budget and feedback patterns
  that rest on it read as leads, which the record's `motion-character` and
  `motion` tokens outrank.
- **Showcase motion.** The restraint findings come from product interfaces.
  A landing page's showcase is seen once, so it is the rare moment the
  frequency rule leaves room for, which Carbon calls expressive motion and
  Kowalski exempts from his speed rule for marketing sites. The budget
  pattern lets it in under three limits the sources already hold: the
  reduced-motion switch, transform and opacity only, and a hero that never
  hides or moves the element Largest Contentful Paint counts.
- **Durations.** The sources agree on the order of magnitude and on duration
  growing with distance, not on one number. The patterns take NN/g's ranges
  for interface motion and leave the rest of a token scale to the record's
  `motion` group.
- **Springs** are set by pace and bounce in SwiftUI and by damping and
  stiffness in Material; both damp effects to no overshoot. No source read
  measured how many presets people can tell apart, so the springs pattern
  keeps Material's three speeds as a default, not a rule.
- **Reduced motion per platform.** The web and Apple platforms hand the app
  a preference it must read and act on: the prefers-reduced-motion media
  feature, and Reduce Motion through UIKit or SwiftUI. Android's *Remove
  animations* acts on the app's motion itself, setting the animator
  duration scale to 0, so every Animator-based animation ends at once,
  fades included. The patterns therefore ask an app on the web or Apple
  platforms to swap movement for a fade or nothing, and on Android to check
  only the motion it runs on its own clock.

## Contradictions recorded

- **A one-second page transition**, as some tutorials show, against the
  duration guidance. NN/g says animation starts to drag at 500 ms and keeps
  400 ms for big movements across large screens; MDN's own example of a
  cross-document transition runs 0.4 s. Material's scale reaches 1000 ms
  and Carbon's 700 ms, but neither assigns that length to moving between
  pages: Material calls its extra-long durations rare, usually for ambient
  transitions without user input, its 1000 ms example an auto-advancing
  carousel, and Carbon's longest token is for background dimming. The
  transitions pattern keeps a page transition within NN/g's range.
- **Material's expressive springs as the default** against the frequency
  rule and the springs pattern's slight overshoot. Material recommends its
  expressive scheme, whose movement bounces, for most situations; four
  sources tie motion to how often it is seen and keep frequent motion
  subtle. The springs pattern keeps a damping ratio of 0.9 as its default
  and leaves a visible bounce to the record's `expressive` motion
  character, for which Material's expressive scheme gives values.
- **Material's slow spatial springs at 650 to 750 ms** on the web, past
  the 500 ms where NN/g says animation starts to drag. The patterns keep
  NN/g's range where the record sets no `motion` tokens; a product built
  on Material's springs sets them in the record's `motion` group, which
  outranks the pattern's ranges.
- **An always-on focus animation** against the frequency rule. A focus
  indicator moves on every keyboard step, which Kowalski says never to
  animate, so the feedback pattern moves focus at once.
- **No animation at all on what the keyboard starts** against softening it.
  Kowalski says never to animate it. NN/g says about 100 ms feels immediate,
  and that a change made in an instant is easily missed. The feedback pattern
  shows the result at once and allows a softening within about 100 ms. That is
  a judgement: no source read compares the two.
- **Opacity's cost.** web.dev names opacity as one of the two cheap
  properties, while NN/g says changing opacity is computationally expensive
  on a lot of platforms when many elements change at once. Both hold: the
  pattern animates opacity, and few elements at a time.

## Patterns considered and dropped

- **Storytelling a page scrolls through**, such as parallax scenes and
  scroll-scrubbed video. It is page narrative, not interface motion, and
  this module does not cover it beyond the reduced-motion switch.
- **A tell for animation on every hover.** No source read counts how often
  generated pages animate hovers against pages people made, so the budget
  pattern states the rule in its solution only.
- **Deriving elapsed time from a clock** for countdowns and progress. It is
  an engineering rule about timers, not about how motion looks, and no
  pattern here needs it.
- **Origin-aware motion**, growing an element from the point of the
  interaction. Material's transition patterns come nearest without stating
  it: its container transform grows the element tapped, such as a card,
  into its detail view, and its enter and exit expands a component away
  from the nearest screen edge, a menu at the top downwards. Both tie
  motion to an element or a screen edge, not to the point a person
  touched, and give no value a pattern here could rest on.

## What the findings do not cover

- **Material Design 3's *Applying easing and duration* page** rendered only
  its title and tabs in the browser, so its guidance on entering and
  exiting was not read; the entrance and exit finding takes Material's
  wording from the Android library's theming document.
- **Browser support for cross-document view transitions** is drawn in a
  widget the fetched pages did not carry, beyond Chrome's own version and
  MDN's limited-availability mark, so no other browser version is cited.
- **The level of conformance** WCAG gives success criterion 2.3.3 is not in
  the Understanding page's source, so no finding states it.
- **What a platform's own animations do under its setting.** The pages read
  do not say whether UIKit's or SwiftUI's own system transitions change
  under Reduce Motion, nor that Jetpack Compose's motion duration scale
  follows Android's *Remove animations*, so the patterns tell an app to
  read the switch itself rather than rely on either, and no finding claims
  either behaviour.
