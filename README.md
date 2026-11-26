# HMD Cementario

Static website ready for Vercel. `index.html` is at the repository root.

## Deploy to Vercel

Import this repository. Use Root Directory `.` (leave it empty in the dashboard), Framework Preset `Other`, no build/install command, and Output Directory `.`. The included `vercel.json` configures the static output.

## Files

- `index.html`: populated Arabic page, including SVG icons.
- `css/`: desktop and mobile styles.
- `js/site.bundle.js`: the working application, including catalog, translations, cart, PDF layout and embedded PDF font/logo.
- `js/pdf-images.js`: embedded product photos for PDF generation.
- `js/vendor/`: local jsPDF, AutoTable and Lucide dependencies.
- `assets/`: images, Arabic font/license and WhatsApp icon used by the website.

Open `index.html` directly, or run `python -m http.server 8080` from this folder.

Orders use one validation button. A valid form prepares the PDF in the background, so clicking validation can download it and immediately open native sharing with the PDF plus complete order message. The customer selects WhatsApp/recipient and confirms in the operating system or WhatsApp. Browsers without native file sharing automatically open the official WhatsApp conversation with the message and download the PDF; attaching that file remains manual because a wa.me URL cannot carry attachments. There are no secondary send/share buttons on the result screen. No backend or paid API is required.

The company WhatsApp destination is **+212 653 454 498** (`212653454498`). The form displays this recipient, and completing native sharing also opens this company's conversation with the order message. Native file sharing still requires the customer to select the recipient.
