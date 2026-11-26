from pathlib import Path
from PIL import Image
import json,base64,io
root=Path(__file__).resolve().parent;images=root/'dist/assets/images';data={}
for key,name in {'hero':'hero-v2.webp','lineup':'product-lineup-v2.webp','rouge':'malagacol-rouge-v2.webp','bleu':'malagacol-bleu-v2.webp','cecol':'cecol-v2.webp','monocouche':'malaga-monocouche-v2.webp'}.items():
    im=Image.open(images/name);im.thumbnail((900,350) if key in ('hero','lineup') else (150,220))
    buf=io.BytesIO();im.save(buf,format='PNG');data[key]='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode()
(root/'dist/js/pdf-images.js').write_text('window.HMD_PDF_IMAGES='+json.dumps(data)+';',encoding='utf-8')
