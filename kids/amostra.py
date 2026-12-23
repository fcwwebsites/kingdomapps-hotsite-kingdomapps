#!/usr/bin/env python3
"""Páginas de download das amostras grátis (destino das páginas de captura do Hotmart Pages).
Gera kids/pt/amostra/<slug>/index.html (noindex). Uso: python3 kids/amostra.py kids"""
import os, sys
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-NJ030BJ0Z8"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-NJ030BJ0Z8');</script>"""
P = {
 "pai-nosso": dict(t="O Pai Nosso", cover="book-pt.jpg", lesson="Lição 1: Deus é o meu Pai", pdf="kingdom-kids-pai-nosso-amostra-gratis.pdf", pages="5 páginas", book="../../pai-nosso/"),
 "familia": dict(t="Família, Presente de Deus", cover="book-familia-pt.jpg", lesson="Lição 1: A primeira família", pdf="kingdom-kids-familia-amostra-gratis.pdf", pages="6 páginas", book="../../familia/"),
}
def page(slug, p):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="robots" content="noindex, nofollow" />
<title>Sua amostra grátis · {p["t"]} · Kingdom Kids</title>
<link rel="icon" href="../../../img/logo.jpg" type="image/jpeg" />
<link rel="stylesheet" href="../../../assets/kids.css" />
{GA}
</head>
<body class="sales">
<header class="nav"><div class="wrap"><a class="brand" href="../../"><img src="../../../img/logo.jpg" alt="" width="42" height="42" /><span>Kingdom Kids</span></a></div></header>
<section class="hero"><div class="wrap">
  <div>
    <h1 class="display">Sua amostra está <em>pronta!</em></h1>
    <p class="lead">{p["t"]} · {p["lesson"]}. PDF em A4, {p["pages"]}, para imprimir em casa.</p>
    <div class="btns"><a class="btn g big" id="dl" href="../../../downloads/{p["pdf"]}" download>Baixar a amostra grátis</a></div>
    <ul class="checks" style="margin-top:22px">
      <li>Imprima em A4, de preferência com a impressora em “ajustar à página”.</li>
      <li>Lápis de cor ou giz de cera funcionam melhor que canetinha.</li>
      <li>Leiam juntos a primeira página antes de pintar e terminem orando com a criança.</li>
    </ul>
    <p class="sub" style="margin-top:18px">Pode imprimir quantas vezes quiser e compartilhar com outras famílias.</p>
  </div>
  <div class="cover"><img src="../../../img/{p["cover"]}" alt="Capa do livro {p["t"]}" width="600" height="600" /></div>
</div></section>
<footer><div class="wrap"><p>Quando quiser o livro completo, <a href="{p["book"]}">veja aqui</a>.<br />© 2026 Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a></p></div></footer>
<script>
document.getElementById('dl').addEventListener('click',function(){{try{{gtag('event','sample_download',{{sample:'{slug}'}});}}catch(e){{}}}});
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.host===location.host)return;try{{gtag('event','click_store',{{store:'br_checkout',link_url:a.href,page_lang:'pt',page:'amostra-{slug}'}});}}catch(err){{}}}},true);
</script>
</body>
</html>
'''
if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "kids"
    for slug, p in P.items():
        d = os.path.join(root, "pt", "amostra", slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(slug, p))
    print("ok")
