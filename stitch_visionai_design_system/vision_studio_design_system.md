---
name: "Vision Studio"
description: "An obsidian-dark, ambient-glow AI vision and multimodal chat workspace built for high-contrast clarity and focused technical workflows."
---

## Overview

Vision Studio is an obsidian-dark multimodal AI workspace designed for developers, visual researchers, and power users working with live vision models. Its personality is **focused, technical, and quietly electric**—stripping away chrome in favor of a pure black canvas where uploaded imagery, crisp typography, and subtle violet ambient lighting command attention.

The design blends **Minimalist Dark-Mode Utility** with **Ambient Glass/Glow Accents**: ultra-dark layered surfaces (`#050507` ground, `#0E0E12` composer and drawer cards) are separated by razor-thin low-contrast hairline borders, punctuated by a signature violet halo around the active prompt composer, an emerald live-connection status pill, and a high-contrast pure white primary send action.

## Colors

Vision Studio is a **dark-mode-first** system anchored in deep obsidian neutrals (`#050507` canvas, `#0E0E12` elevated cards) paired with a vibrant violet brand identity (`#9333EA` / `#A855F7`) for the assistant avatar and prompt composer halo.

- **Primary (Studio Violet):** Anchors the `K` assistant avatar badge, thinking indicator pulse, and the soft ambient glow framing the prompt input card.
- **Secondary (Live Emerald):** Reserved strictly for active runtime and backend health indicators (such as the `Rust / Live API` status pill).
- **Tertiary (Verify Blue):** Used for small confirmation and validation badges inside inputs.
- **High-Contrast Action (Pure White):** The primary send CTA (`↑`) uses a pure white circular surface with black iconography to stand out unmistakably against the dark composer.
- **Obsidian Neutrals:** Tiered near-black surfaces create depth without heavy drop shadows, using subtle `#27272E` borders to define cards, preset chips, and settings drawers.

```yaml
colors:
  obsidian-void: "#050507"
  obsidian-card: "#0E0E12"
  obsidian-elevated: "#18181D"
  obsidian-border: "#27272E"
  violet-glow: "#A855F7"
  live-emerald: "#22C55E"
  verify-blue: "#1D9BF0"
  light:
    primary: "#7800CE"
    on-primary: "#FFFFFF"
    primary-container: "#9333EA"
    on-primary-container: "#F6E6FF"
    secondary: "#006E2F"
    on-secondary: "#FFFFFF"
    secondary-container: "#6BFF8F"
    on-secondary-container: "#007432"
    tertiary: "#00568A"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#006FB0"
    on-tertiary-container: "#E0EDFF"
    error: "#B91A24"
    on-error: "#FFFFFF"
    error-container: "#FFDAD7"
    on-error-container: "#930013"
    background: "#FBF8FC"
    on-background: "#1B1B1E"
    surface: "#FBF8FC"
    surface-dim: "#DCD9DD"
    surface-bright: "#FBF8FC"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F6F2F7"
    surface-container: "#F0EDF1"
    surface-container-high: "#EAE7EB"
    surface-container-highest: "#E4E1E6"
    on-surface: "#1B1B1E"
    surface-variant: "#ECDEF3"
    on-surface-variant: "#4D4354"
    outline: "#7E7386"
    outline-variant: "#CFC2D7"
    inverse-surface: "#303033"
    inverse-on-surface: "#F3F0F4"
    inverse-primary: "#DDB8FF"
    shadow: "#000000"
    scrim: "#000000"
  dark:
    primary: "#DDB8FF"
    on-primary: "#490080"
    primary-container: "#9333EA"
    on-primary-container: "#F6E6FF"
    secondary: "#4AE176"
    on-secondary: "#003915"
    secondary-container: "#00B954"
    on-secondary-container: "#004119"
    tertiary: "#99CBFF"
    on-tertiary: "#003354"
    tertiary-container: "#006FB0"
    on-tertiary-container: "#E0EDFF"
    error: "#FFB3AD"
    on-error: "#68000A"
    error-container: "#930013"
    on-error-container: "#FFDAD7"
    background: "#050507"
    on-background: "#E4E1E6"
    surface: "#0E0E12"
    surface-dim: "#050507"
    surface-bright: "#27272E"
    surface-container-lowest: "#050507"
    surface-container-low: "#121216"
    surface-container: "#18181D"
    surface-container-high: "#222228"
    surface-container-highest: "#2C2C34"
    on-surface: "#F3F0F4"
    surface-variant: "#27272E"
    on-surface-variant: "#A1A1AA"
    outline: "#71717A"
    outline-variant: "#27272E"
    inverse-surface: "#FFFFFF"
    inverse-on-surface: "#09090B"
    inverse-primary: "#861FDD"
    shadow: "#000000"
    scrim: "#000000"
```

## Typography

Vision Studio pairs **Red Hat Display** for bold, geometric greetings and drawer headers with **Commissioner** for clean, highly legible UI copy and **Source Code Pro** for model identifiers, API keys, and storage keys.

- **Display & Headlines:** Bold (`700`) Red Hat Display with tight tracking (`-0.02em`) anchors hero prompts such as *"What’s the opening move?"*.
- **Uppercase Drawer Titles:** Settings panel headers use `title-sm` in bold uppercase with wide letter spacing (`0.06em`).
- **Technical Metadata:** Model pills (`gemini-3.5-flash-lite`), image dimensions (`1024×1024`), and `localStorage` references use Source Code Pro for instant scannability.

```yaml
typography:
  display-lg:
    fontFamily: "Red Hat Display"
    fontSize: 40px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -0.8px
  display-lg-mobile:
    fontFamily: "Red Hat Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Red Hat Display"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.5px
  headline-md:
    fontFamily: "Red Hat Display"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.3px
  title-md:
    fontFamily: "Red Hat Display"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-sm:
    fontFamily: "Red Hat Display"
    fontSize: 13px
    fontWeight: 700
    lineHeight: 18px
    letterSpacing: 0.8px
  body-lg:
    fontFamily: "Commissioner"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Commissioner"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Commissioner"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Commissioner"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Commissioner"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Commissioner"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.2px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 11px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

The workspace uses a **Centered Canvas with Floating Utility Chrome** on desktop (`max-width: 760px` for the active chat thread and prompt composer) and a **Fluid Single-Column** layout on mobile (`16px` horizontal padding).

- **Top Utility Bar:** Spans full viewport width (`20px`–`24px` outer padding) with left-aligned session controls (`Close`, `New Chat`) and right-aligned runtime status (`Rust / Live API`) and settings trigger.
- **Floating Settings Drawer:** Anchored on the right (`360px`–`400px` width, `16px`–`24px` inset from viewport edges) when open, overlaying the canvas without shifting the centered prompt composer.
- **Spacing Rhythm:** Built on a strict `4px` base unit (`8px`, `12px`, `16px`, `24px`, `32px`). Component internals use `8px`–`16px` padding, while major canvas sections use `24px`–`48px` vertical separation.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 32px
  page-margin: 24px
```

## Elevation & Depth

Vision Studio relies on **Low-Contrast Hairline Borders + Ambient Glow** rather than heavy drop shadows:

- **Base Canvas (`#050507`):** Pure obsidian ground with zero texture.
- **Elevated Cards & Drawers (`#0E0E12`):** Separated from the ground by a `1px` solid `#27272E` border (`outline-variant`).
- **Focused Prompt Composer:** Surrounded by a soft, diffused violet outer halo (`0 0 28px -4px rgba(168, 85, 247, 0.28)`) and a subtle violet-tinted border (`rgba(168, 85, 247, 0.35)`) to signal active input readiness.
- **Floating Settings Drawer:** Combines a `1px` `#27272E` border with a deep ambient shadow (`0 24px 48px rgba(0, 0, 0, 0.75)`) to float cleanly above the workspace.

## Shapes

The system uses **Generous Pill & Squircle Geometry** to soften the stark obsidian palette:

- **Top-bar actions, preset chips, and status pills:** Fully rounded (`9999px` / `full`) for effortless scanning.
- **Assistant Avatar (`K`):** Compact squircle (`8px` / `DEFAULT`).
- **Inputs & Select Controls:** Medium rounded rectangles (`12px` / `md`).
- **Prompt Composer, Chat Bubbles, & Settings Drawer:** Large rounded containers (`20px` / `xl`) that frame media and text comfortably.

```yaml
rounded:
  sm: 6px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 20px
  full: 9999px
```

## Motion & Micro-interaction

Motion in Vision Studio is **crisp, restrained, and functional**. Interactive controls respond immediately (`120ms`), while floating drawers and message bubbles enter with smooth deceleration (`220ms`). Ambient violet glow shifts subtly on focus without continuous looping animations, except for the gentle pulse on the `Thinking...` status dot. All transitions respect `prefers-reduced-motion`.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 160ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
  glow-focus:
    duration: 240ms
    delay: 0ms
    timingFunction: ease-in-out
```

## Voice & Content Strategy

Vision Studio speaks like a **sharp, collaborative studio partner**: concise, direct, and technically transparent.

- **Tone:** Confident, minimal, and action-oriented (e.g., *"What’s the opening move?"*, *"Thinking..."*). Avoids filler, exclamation marks, and overly chatty pleasantries.
- **Capitalisation:** Title Case for preset chips (`Moody Portrait Preset`), top-bar pills (`New Chat`, `Rust / Live API`), and field labels (`Backend Mode`, `Greeting Name`); ALL CAPS with wide tracking for panel headers (`VISION STUDIO SETTINGS`); sentence case for prompts and helper text.
- **Technical Transparency:** Explicitly surfaces model IDs (`gemini-3.5-flash-lite`), image dimensions (`1024×1024`), and storage behavior (`Saved in localStorage (obsidian_gemini_key).`) so power users always know what is running.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
