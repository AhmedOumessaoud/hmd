# Generated assets

## High quality logo and icons

`dist/assets/images/logo-hd.svg` is a clean vector reconstruction of the supplied brand, with all lettering converted to outlines. `logo-hd.png` is its transparent 4800px-wide raster export. `logo-mark.svg` is the matching symbol. The initial ImageGen logo attempt was rejected because of glow/halo artifacts; the delivered logo uses native vector paths for crisp edges. Original cropped logo.png is retained.

`dist/assets/icons/` contains 23 individual SVG icons, including the WhatsApp mark. Other interface icons use Lucide; its license is in `dist/js/vendor/LUCIDE-LICENSE`. Rebuild the icon exports with `node create-icons.cjs`. Download/share/order buttons now display icons as well.

Mode: built-in ImageGen. All production assets are copied into this checkout and optimized as WebP. The logo and original product crops are retained from the supplied reference. No entire reference screenshot is used as the page background.

## Generation prompts

`dist/assets/images/hero-v2.webp`

Photorealistic premium architectural advertisement photograph, wide landscape. Contemporary white marble clad Moroccan luxury villa, floor to ceiling glass, flat roofs, tropical landscaping, vivid azure sky with a few white clouds. Villa occupies LEFT HALF; RIGHT HALF is clean deep navy blue gradient negative space for Arabic headline to be added in HTML, no text in image. Bottom quarter is polished pale marble terrace with enough room to overlay four cement bags in HTML. Rich vivid blue, orange sunlight accents, crisp bright daylight. No logos, no products, no text, no watermarks. Hero background for construction company.

`dist/assets/images/applications/pool-v2.webp`

Photorealistic landscape architectural photo of a pristine turquoise swimming pool edged in white marble tiles, modern Moroccan luxury villa garden, lush green plants, bright sunny blue sky. Close view of water and pool edge, premium construction materials advertising, crisp realistic reflections. No people, no text, no logos, no overlays.

`dist/assets/images/applications/tiles-v2.webp`

Photorealistic landscape photograph of a luxury contemporary interior with polished white marble floor tiles and subtle grey veins, large glazing, white marble columns and warm neutral furniture visible far in background. Focus on flawless reflective tiled floor, bright natural light, premium construction materials advertising. No people, no text, no logos.

`dist/assets/images/applications/facade-v2.webp`

Photorealistic landscape architecture photograph of a contemporary white marble and white rendered villa facade, large floor to ceiling windows, flat roof, tropical green plants in foreground, sunny vivid blue sky. Premium Moroccan construction materials advertising, crisp detail. No people, no text, no logos.

`dist/assets/images/craft-v2.webp`

Photorealistic landscape closeup of an artisan hand wearing orange and grey work glove using a metal notched trowel to spread fresh grey tile adhesive into precise parallel grooves across a substrate. Hand and trowel on left half, adhesive grooves across frame, professional construction editorial, high detail, soft natural light. No text, no logos.

`dist/assets/images/about-v2.webp`

Premium photorealistic architectural visualization of a modern light grey industrial building exterior, glass entrance and clean metal cladding, small landscaping, bright sky, no signage, no logos, no text, no people. Landscape horizontal photograph, construction industry brand illustration. The building is illustrative, not a photograph of any real company.

`dist/assets/images/product-lineup-v2.webp` and the individual `*-v2.webp` product crops:

Edit target: attached HMD Cementario landing reference. Extract ONLY the four cement bags from the top hero photograph into a single isolated high resolution product lineup on a genuinely transparent background. Preserve the exact packaging designs, original branding and letter shapes from the reference. From left to right: white burgundy Malaga Monocouche bag; white red Malagacol C2 bag; white blue Malagacol C2TE bag; orange CeCol bag. Four fully visible upright bags side by side, no overlapping, consistent baseline, each separated by narrow transparent space. Do not include any architecture, headline, UI, advantages strip, cards, or page elements. Do not redesign or invent packaging. Keep photographic crinkled paper texture, sharp clear labels, original logos. Landscape product lineup suitable for overlaying onto a website hero.

## Verification

Generated photography and product lineup visually inspected. DOM interaction checks cover all products, mixed and large quantities, quantity validation, empty orders, phone validation, Arabic customer data, language switching, SVG replacement, details, persistence and WhatsApp encoding. Actual jsPDF output with four products and lengthy Arabic notes was generated and visually inspected across four pages. Browser screenshot verification at the requested viewport sizes remains unavailable due to the browser access host limitation; DOM tests do not verify CSS layout. Native file sharing requires verification on a supporting device; the unsupported fallback was tested.
