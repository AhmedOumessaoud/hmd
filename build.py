"""Build a classic script that runs under both file:// and static HTTP hosting."""
from pathlib import Path
import re,base64,json
root=Path(__file__).resolve().parent
dist=root/'dist'
assets={'font':base64.b64encode((dist/'assets/fonts/Amiri-Regular.ttf').read_bytes()).decode(),'logo':'data:image/png;base64,'+base64.b64encode((dist/'assets/images/logo-hd.png').read_bytes()).decode()}
chunks=['window.HMD_PDF_ASSETS='+json.dumps(assets)+';','(()=>{\n"use strict";']
for name in ['products','cart','translations','pdf','app']:
    source=(dist/f'js/{name}.js').read_text(encoding='utf-8')
    source=re.sub(r"import\{.*?\}from\s*'[^']+';",'',source)
    source=re.sub(r'\bexport\s+','',source)
    chunks.append(source)
chunks.append('})();')
(dist/'js/site.bundle.js').write_text('\n'.join(chunks),encoding='utf-8')
index=dist/'index.html'
html=index.read_text(encoding='utf-8').replace('<script type="module" src="js/app.js"></script>','<script src="js/site.bundle.js"></script>')
index.write_text(html,encoding='utf-8')
print('Built local-file compatible JavaScript and embedded PDF assets.')
