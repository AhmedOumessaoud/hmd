# HMD Cementario

Static HTML5, CSS and vanilla JavaScript site. No build process or backend required. All production files are in `dist/`.

## Run

Open `dist/index.html` directly by double-clicking: the page, order flow and PDF generation support `file://`. Alternatively run `python -m http.server 8080 --directory dist` and open http://localhost:8080.

The production page uses a classic `js/site.bundle.js`, with embedded PDF font and logo data so local files do not need fetch or module loading. After changing JavaScript source modules, run `python build.py` to rebuild this bundle. The HTML includes populated initial Arabic content and SVG icons so it remains visible before JavaScript initializes.

## Deploy

Upload the contents of `dist/` to any static web host. No Node dependencies are required. The Sites hosting manifest points to `dist`. For a custom domain, replace the canonical URL and absolute Open Graph image URL in `dist/index.html`. The social preview is `assets/images/og-image.jpg` (1200 × 630).

## Update

- Catalog, weights, classifications and company contacts: `dist/js/products.js`.
- Arabic/French copy: `dist/js/translations.js`.
- Order validation and interactions: `dist/js/app.js`.
- PDF layout, order message: `dist/js/pdf.js`.
- Brand styling and breakpoints: `dist/css/style.css`, `responsive.css`, the reference layer `reference.css`, and the portrait mobile layout in `mobile.css` (up to 767px).
- If the phone or address changes, also update the visible footer, contact links and FAQ copy in index.html/translations.js.

The supplied materials consisted of composite design references. The logo is cropped from the reference. On the user's subsequent request, six new photographic illustrations and a transparent product lineup were generated using the built-in ImageGen tool. The lineup uses the original reference as the packaging source; AI reconstruction may introduce small lettering differences. Original product crops remain available without the `-v2` suffix for replacement. The industrial building is explicitly captioned as an illustration. Product classifications follow the supplied brief; technical compatibility must be confirmed by the company. Asset paths and generation prompts are recorded in `ASSETS.md`.

Icons use the locally bundled Lucide SVG library. No emoji or text glyphs are used for navigation, product benefits, cart controls, application icons, or contact icons.

## Orders and privacy

Only quantities and language are stored in localStorage. Customer details and PDF files remain in memory until the page is closed or refreshed. Orders are prepared locally; no order has been sent until the customer sends and confirms it with the company. PDF generation embeds the bundled Amiri Arabic font (SIL Open Font License); jsPDF performs Arabic shaping. PDF business labels are French. Prices are deliberately omitted.

The PDF is downloaded after generation, with a repeat download option. Native file sharing appears only when supported. A separate WhatsApp button opens the official company conversation with the order text; it cannot attach a PDF automatically. Customers must attach their downloaded PDF, or use native sharing and select a recipient. Native sharing requires HTTPS or localhost and device/browser support. Google Fonts supplies the website fonts, with local system fallbacks. jsPDF, AutoTable and the PDF Arabic font are served locally.

The order document now follows the supplied bilingual design: architectural header, customer and supplier panels, illustrated product table, bag/kg/tonne totals, pending status and an unsigned confirmation area. The app opens the official WhatsApp conversation after PDF generation with the complete order text. If the popup is blocked, the WhatsApp button remains available. Native sharing includes both the PDF and the full order message; the customer chooses the app and recipient and confirms sending. No WhatsApp message is sent automatically.

PDF pictures are embedded locally in `dist/js/pdf-images.js` so direct file opening works. Recreate them after image changes with `python prepare-pdf-assets.py`, then run `python build.py`.

Quantities range from 0 to 999999 bags per product. Technical suitability, pricing, availability and delivery must be confirmed by HMD Cementario. There is no payment, login or backend database.
