# Theme

`tdei-theme.css` follows the TDEI Brand Guidelines & Developer Style Guide (v1.0).

## Logo

The official TDEI logo is saved here as `theme/tdei-logo.png`, downloaded from:

https://portal.tdei.us/static/media/tdei-logo.699be3e7d0d3a228fa88.png

Keep a copy in the repo rather than linking to the portal: the portal's file name
contains a build hash and changes when the portal is redeployed.
Use the logo only as the brand owners allow.

The certificate uses the TCAT logo, saved here as `theme/tcat-logo.png`, downloaded from:

https://taskarcenteratuw.github.io/tcat-wiki/resources/images/logo/tcat/logo-dark.png

## Rules from the style guide

- Montserrat for titles and section headers; Open Sans for body text; JetBrains Mono for code.
- Use the CSS variables, not raw hex values, in new styles.
- Flat colors only (no gradients). SVG icons, no emojis in headings or controls.
- WCAG AA contrast (4.5:1 for normal text) and a visible keyboard focus ring.
- TDEI Green (#479fa1) and Cyan (#59c3c8) are too light for text on white: use them for borders only.
