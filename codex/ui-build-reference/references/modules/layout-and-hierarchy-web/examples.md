# Examples: layout and hierarchy on the web

A worked bad and good example for each pattern, in the patterns' order.
Every example is invented.

## layout-and-hierarchy-web/budget-the-hero-against-largest-contentful-paint

**Bad.**

```css
.hero { background: url("hero-4000px.png") center / cover; }
.hero h1 { opacity: 0; animation: rise 1.2s 0.6s forwards; }
```

**Good.**

```html
<section class="hero">
  <img src="hero-1200.avif" srcset="hero-800.avif 800w, hero-1200.avif 1200w"
       sizes="100vw" width="1200" height="675" alt="">
  <h1>Plan the week in one place</h1>
</section>
```

## layout-and-hierarchy-web/size-full-height-sections-with-small-viewport-units

**Bad.**

```css
.welcome { height: 100vh; }
```

**Good.**

```css
.welcome { min-height: 100vh; min-height: 100svh; }
```
