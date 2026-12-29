# Human Error

Source for the Human Error site. Bringing tomorrow's problems today.

Plain static files, no build step.

- `index.html` is the home page
- `numeric-keyboard/` is the project page for Number Keyboard - Digits
- `numeric-keyboard/privacy/` is its privacy policy (the App Store Privacy Policy URL)
- `numeric-keyboard/support/` is its support page (the App Store Support URL)
- `whiteboard/` is the project page for Whiteboard - Draw & Mind Map, with `privacy/` and `support/` laid out the same way
- `lesson-notes/` is the project page for Lesson Notes, with `privacy/` and `support/` laid out the same way
- `wavelength/` is the project page for Wavelength, with `privacy/` and `support/` laid out the same way. The policy text must match `PrivacyPolicyView.swift` in the app
- `twelvemonth/` holds the `privacy/` and `support/` pages of Twelvemonth, a year planner in development (no project page yet). The app links to both addresses. It has its own `favicon.svg`, `favicon.ico` and `apple-touch-icon.png`, drawn from the app icon
- `assets/` holds the shared stylesheet and theme script
- `favicon.svg`, `favicon.ico` and `apple-touch-icon.png` are the site icon; the two bitmap files are made from the SVG with `rsvg-convert` and `magick` (the touch icon is rendered without rounded corners, because iOS adds its own)
- `.github/workflows/pages.yml` publishes the site with GitHub Actions on each push to `main`; it first checks that each local link points to a file
- `404.html` is the not-found page GitHub Pages serves
- `.nojekyll` tells GitHub Pages to serve the files as they are

Each new project gets its own folder next to `numeric-keyboard/` and a card in the APPS stack on the home page.

Press `t` on any page to swap between green and amber phosphor. Press `p`, use the plain view button, or add `?view=plain` to a URL for a plain version of the same page.
