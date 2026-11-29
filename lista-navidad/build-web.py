# Genera navidad/index.html (web independiente, sin Claude) a partir de lista-navidad/index.html
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root/"lista-navidad"/"index.html").read_text()
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
cut = src.index("</style>") + len("</style>")
head, body = src[:cut], src[cut:]
base = "https://amariscaljafr-sudo.github.io/orbita/navidad/"
page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Ábrela, que tiene sorpresa.">
<meta property="og:title" content="Mi carta de Navidad 🎄">
<meta property="og:description" content="Ábrela, que tiene sorpresa 🎁">
<meta property="og:image" content="{base}preview.jpg">
<meta property="og:url" content="{base}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E🎄%3C/text%3E%3C/svg%3E">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
{head.replace("<title>Deseos de Navidad 2026</title>", "<title>Mi carta de Navidad 🎄</title>")}
</head>
<body>
{body}
</body>
</html>
'''
(root/"navidad"/"index.html").write_text(page)
print("ok")
