from pathlib import Path
from urllib.parse import urlparse
import sys
root=Path(__file__).parent
url=sys.argv[1].rstrip('/')
assert urlparse(url).scheme=='https' and urlparse(url).netloc, 'Introduce URL HTTPS válida'
paths=['','empresa/','servicios/','materiales/']
for path in paths:
 f=root/path/'index.html'; s=f.read_text(); s=s.replace('</head>',f'<link rel="canonical" href="{url}/{path}"><meta property="og:url" content="{url}/{path}"></head>'); f.write_text(s)
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{url}/{x}</loc></url>' for x in paths)+'</urlset>')
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {url}/sitemap.xml\n')
