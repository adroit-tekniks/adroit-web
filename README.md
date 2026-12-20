# adroit-web

Website for **Adroit Tekniks Limited**: plain HTML, CSS and JavaScript with no build step. Vercel serves the files as they are.

## Files
- `index.html`: home page
- `tonba-solar-freezer.html`, `inverters.html`, `solar-charge-controllers.html`, `food-production-equipment.html`: product pages
- `about.html`, `contact.html`, `404.html`
- `styles.css`, `script.js`, `favicon.svg`

## Adding photos
1. Put the photo in an `images/` folder, for example `images/tonba-freezer.jpg` (JPG, about 1600 px wide, under 400 kB).
2. Replace the matching placeholder:
   `<div class="ph" ...>Photo: TONBA Solar Freezer</div>`
   with
   `<img class="photo" src="images/tonba-freezer.jpg" alt="TONBA Solar Freezer" width="1600" height="900" loading="lazy">`

## Specifications
Values that are not known yet appear on the site as *To be confirmed*. Replace them in the product page's specification table.
