#!/usr/bin/env python3
"""Páginas de download das amostras grátis (destino das páginas de captura do Hotmart Pages).
Gera kids/pt/amostra/<slug>/index.html (noindex). Uso: python3 kids/amostra.py kids"""
import os, sys
GA = """<script src="https://id.kingdomapps.net/analytics.js" data-app="kids" defer></script>"""
PAY = {"pn": "https://pay.hotmart.com/D109034180M", "fa": "https://pay.hotmart.com/D109036759E", "kit": "https://pay.hotmart.com/S109036872Q"}
P = {
 "pai-nosso": dict(t="O Pai Nosso", cover="book-pt.jpg", lesson="Lição 1: Deus é o meu Pai", pdf="kingdom-kids-pai-nosso-amostra-gratis.pdf", pages="5 páginas", book="../../pai-nosso/",
   form="qLu4VXO", pay=PAY["pn"], price="14,90",
   h1="Ensine seu filho a <em>orar</em> como Jesus ensinou",
   lead="Baixe grátis a Lição 1 do livro bíblico de colorir O Pai Nosso: “Deus é o meu Pai”. PDF em A4 para imprimir em casa, para crianças de 4 a 12 anos.",
   steps=[("pn-licao.jpg","Leiam juntos","A frase do Pai Nosso, um versículo para memorizar e uma ideia simples."),("pn-pinte.jpg","Pinte o desenho","Um desenho grande com a frase da lição em letras para colorir."),("pn-ore.jpg","Ore e brinque","Cobrir a palavra, completar o versículo e escrever a própria oração.")],
   full="O livro completo tem 10 lições, uma para cada frase da oração que Jesus ensinou."),
 "familia": dict(t="Família, Presente de Deus", cover="book-familia-pt.jpg", lesson="Lição 1: A primeira família", pdf="kingdom-kids-familia-amostra-gratis.pdf", pages="6 páginas", book="../../familia/",
   form="d3u0rEz", pay=PAY["fa"], price="12,90",
   h1="Mostre ao seu filho que a família é <em>ideia de Deus</em>",
   lead="Baixe grátis a Lição 1 do livro bíblico de colorir Família, Presente de Deus: “A primeira família”. PDF em A4 para imprimir em casa, para crianças de 4 a 12 anos.",
   steps=[("fa-licao.jpg","A história bíblica","Adão e Eva no Éden, um versículo e a grande ideia da lição."),("fa-cena.jpg","Pinte a cena","Uma cena da história para colorir, com a turma escondida."),("fa-pinte.jpg","Pinte o desenho","Um segundo desenho com a frase da lição."),("fa-ore.jpg","Ore e brinque","Atividades e uma oração pela família.")],
   full="O livro completo tem 6 histórias bíblicas sobre a família, do Éden à grande família de Deus."),
 "serie-pai-nosso": dict(kind="serie", t="O Pai Nosso", cover="vendas/spn-cover.jpg", lesson="Lição 1: Deus é o meu Pai", pdf="kingdom-kids-serie-pai-nosso-licao-1-gratis.pdf", pages="12 páginas", book="../../serie-pai-nosso/",
   form="6kur7KB", pay="https://pay.hotmart.com/Y109034209M", price="19,90",
   h1="Ensine as crianças a <em>orar</em> como Jesus ensinou",
   lead="Baixe grátis a Lição 1 da série O Pai Nosso, “Deus é o meu Pai”: guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
   steps=[('spn-s1.jpg', 'Capa da lição', 'O tema, o versículo-chave e o resumo da lição.'), ('spn-s2.jpg', 'Guia de quem ministra', 'Objetivo, abertura, história, convite e oração.'), ('spn-s3.jpg', 'Atividades por idade', 'Páginas para 4 a 6, 7 a 9 e 10 a 12 anos.'), ('spn-s4.jpg', 'Devocional em família', 'Para a família continuar em casa durante a semana.')],
   full="A série completa tem 10 lições, uma para cada frase da oração que Jesus ensinou."),
 "serie-familia": dict(kind="serie", t="Família, Presente de Deus", cover="vendas/sfa-cover.jpg", lesson="Lição 1: A primeira família", pdf="kingdom-kids-serie-familia-licao-1-gratis.pdf", pages="12 páginas", book="../../serie-familia/",
   form="O7u1eJe", pay="https://pay.hotmart.com/H109036575Q", price="19,90",
   h1="Mostre às crianças que a família é <em>ideia de Deus</em>",
   lead="Baixe grátis a Lição 1 da série Família, Presente de Deus, “A primeira família”: guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
   steps=[('sfa-s1.jpg', 'Capa da lição', 'O tema, o versículo-chave e o resumo da lição.'), ('sfa-s2.jpg', 'Guia de quem ministra', 'Objetivo, abertura, história, convite e oração.'), ('sfa-s3.jpg', 'Atividades por idade', 'Páginas para 4 a 6, 7 a 9 e 10 a 12 anos.'), ('sfa-s4.jpg', 'Devocional em família', 'Para a família continuar em casa durante a semana.')],
   full="A série completa tem 6 lições bíblicas sobre a família, do Éden à grande família de Deus."),
 "serie-pascoa": dict(kind="serie", t="A Verdadeira Páscoa", cover="vendas/spa-cover.jpg", lesson="Lição 1: Por que existe a Páscoa?", pdf="kingdom-kids-serie-pascoa-licao-1-gratis.pdf", pages="12 páginas", book="../../serie-pascoa/",
   form="QXuYAl2", pay="https://pay.hotmart.com/H109275642A", price="19,90",
   h1="A Páscoa de verdade, do <em>Éden</em> ao túmulo vazio",
   lead="Baixe grátis a Lição 1 da série A Verdadeira Páscoa, “Por que existe a Páscoa?”: guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
   steps=[('spa-s1.jpg', 'Capa da lição', 'O tema, o versículo-chave e o resumo da lição.'), ('spa-s2.jpg', 'Guia de quem ministra', 'Objetivo, abertura, história, convite e oração.'), ('spa-s3.jpg', 'Atividades por idade', 'Páginas para 4 a 6, 7 a 9 e 10 a 12 anos.'), ('spa-s4.jpg', 'Devocional em família', 'Para a família continuar em casa durante a semana.')],
   full="A série completa tem 6 lições, da promessa de Deus ao túmulo vazio e à volta de Jesus."),
 "serie-natal": dict(kind="serie", t="O Verdadeiro Natal", cover="vendas/sna-cover.jpg", lesson="Lição 1: A estrela", pdf="kingdom-kids-serie-natal-licao-1-gratis.pdf", pages="12 páginas", book="../../serie-natal/",
   form="bMuld3j", pay="https://pay.hotmart.com/K109333887T", price="19,90",
   h1="Cada símbolo do Natal aponta para <em>Jesus</em>",
   lead="Baixe grátis a Lição 1 da série O Verdadeiro Natal, “A estrela”: guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
   steps=[('sna-s1.jpg', 'Capa da lição', 'O tema, o versículo-chave e o resumo da lição.'), ('sna-s2.jpg', 'Guia de quem ministra', 'Objetivo, abertura, história, convite e oração.'), ('sna-s3.jpg', 'Atividades por idade', 'Páginas para 4 a 6, 7 a 9 e 10 a 12 anos.'), ('sna-s4.jpg', 'Devocional em família', 'Para a família continuar em casa durante a semana.')],
   full="A série completa tem 5 lições: a estrela, a manjedoura, o presente, o anjo e a festa."),
}

def form(fid):
    # Código do formulário do Hotmart Send (mesma estrutura do "Copiar código"), só com classes de estilo
    return f'''<form class="kkform" klicksend-form-id='{fid}' autocomplete='off' method="post" action="//handler.send.hotmart.com/subscription/{fid}?hotfeature=53">
  <label for="first_name">Seu primeiro nome</label>
  <input type="text" autocomplete="off" name="first_name" id="first_name" placeholder="Ex.: Maria" value="" >
  <label for="email">Seu melhor e-mail</label>
  <input type="email" autocomplete="off" name="email" id="email" placeholder="voce@email.com" value="" required>
  <div klicksend-gdpr-text class="gdpr"><p>Esses dados serão utilizados para entrarmos em contato com você e disponibilizarmos mais conteúdos e ofertas. Caso você não queira mais receber os nossos e-mails, cada e-mail que você receber incluirá ao final um link que poderá ser usado para remover o seu e-mail da nossa lista de distribuição.</p><p>Para mais informações, acesse: <a href="https://hotmart.com/pt-br/legal/privacidade-de-dados/" target="_blank" rel="noopener">hotmart.com/pt-br/legal/privacidade-de-dados</a></p></div>
  <div class="agree"><input type="checkbox" autocomplete="off" name="gdpr" id="gdpr" value="Concordo em receber os e-mails" required> <label for="gdpr">Concordo em receber os e-mails</label></div>
  <div style="position: absolute; left: -5000px;" aria-hidden="true"><input type="text" autocomplete='new-password' name="b_{fid}" tabindex="-1" value=""></div>
  <button klicksend-form-submit-id='{fid}' class="btn g big">Quero a amostra grátis</button>
  <script>
  var pageParams = new URLSearchParams(window.location.search);
  var form = document.querySelector('form[klicksend-form-id="{fid}"]');
  var formActionUrl = new URL(form.action);
  var formActionSearchParams = formActionUrl.searchParams.size > 0 ? formActionUrl.searchParams.toString() + '&' : '';
  var combinedParams = formActionSearchParams + pageParams.toString();
  form.action = formActionUrl.origin + formActionUrl.pathname + '?' + combinedParams;
  form.addEventListener('submit', function(){{ try{{ gtag('event','generate_lead',{{sample:'{fid}'}}); }}catch(e){{}} }});
  </script>
</form>'''

def buy_block(p, rel):
    if p.get("kind") == "serie":
        return f'''<section class="block alt"><div class="wrap narrow" style="text-align:center">
  <h2>Quer a série completa?</h2>
  <p class="sub">{p["full"]}</p>
  <div class="btns center"><a class="btn g big" href="{p["pay"]}">Quero a série · R$ {p["price"]}</a></div>
  <p style="margin-top:14px"><a href="{rel}{p["book"][6:]}">Ver a série por dentro</a></p>
</div></section>'''
    return f'''<section class="block alt"><div class="wrap narrow" style="text-align:center">
  <h2>Quer o livro completo?</h2>
  <p class="sub">{p["full"]} Ou leve os dois livros juntos no kit, que sai mais em conta.</p>
  <div class="btns center"><a class="btn y big" href="{p["pay"]}">Comprar o livro · R$ {p["price"]}</a><a class="btn g big" href="{PAY["kit"]}">Kit com os 2 livros · R$ 22,90</a></div>
  <p style="margin-top:14px"><a href="{rel}{p["book"][6:]}">Ver o livro por dentro</a></p>
</div></section>'''

def capture(slug, p):
    steps = "".join(f'<figure class="pg"><img src="../../../img/vendas/{i}" alt="{h}" loading="lazy" width="760" height="1075" /><figcaption><b>{h}</b>{t}</figcaption></figure>' for i,h,t in p["steps"])
    url = f"https://kingdomapps.net/kids/pt/amostra-gratis/{slug}/"
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="theme-color" content="#F7B500" />
<title>Amostra grátis · {p["t"]} · Kingdom Kids</title>
<meta name="description" content="{p["lead"]}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:locale" content="pt_BR" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="Amostra grátis · {p["t"]}" />
<meta property="og:description" content="{p["lead"]}" />
<meta property="og:image" content="https://kingdomapps.net/kids/img/{p["cover"]}" />
<link rel="icon" href="../../../img/logo.jpg" type="image/jpeg" />
<link rel="preload" href="../../../fonts/luckiest-guy.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="../../../assets/kids.css" />
{GA}
</head>
<body class="sales">
<header class="nav"><div class="wrap"><a class="brand" href="../../"><img src="../../../img/logo.jpg" alt="" width="42" height="42" /><span>Kingdom Kids</span></a></div></header>
<section class="hero"><div class="wrap">
  <div>
    <span class="chip" style="background:var(--green);color:#fff;border-color:var(--ink)">Amostra grátis</span>
    <h1 class="display" style="margin-top:14px">{p["h1"]}</h1>
    <p class="lead">{p["lead"]}</p>
    <div class="formbox">{form(p["form"])}</div>
  </div>
  <div class="cover"><img src="../../../img/{p["cover"]}" alt="Capa de {p["t"]}" width="600" height="600" /></div>
</div></section>
<section class="block"><div class="wrap">
  <h2>O que vem na amostra</h2>
  <p class="sub">A {p["lesson"]} completa, com as páginas reais do material.</p>
  <div class="pages n{len(p["steps"])}">{steps}</div>
</div></section>
{buy_block(p, "../../")}
<footer><div class="wrap"><p>Feito por Feijão e Suzana Costa, pastores do ministério infantil.<br />© 2026 Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a> · <a href="https://kingdomapps.net/privacidade/" data-ka-cookies>Cookies</a></p></div></footer>
<script>
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.host===location.host)return;try{{gtag('event','click_store',{{store:'br_checkout',link_url:a.href,page_lang:'pt',page:'amostra-gratis-{slug}'}});}}catch(err){{}}}},true);
</script>
</body>
</html>
'''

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
  <div class="cover"><img src="../../../img/{p["cover"]}" alt="Capa de {p["t"]}" width="600" height="600" /></div>
</div></section>
{buy_block(p, "../../")}
<footer><div class="wrap"><p>© 2026 Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a> · <a href="https://kingdomapps.net/privacidade/" data-ka-cookies>Cookies</a></p></div></footer>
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
        d2 = os.path.join(root, "pt", "amostra-gratis", slug); os.makedirs(d2, exist_ok=True)
        open(os.path.join(d2, "index.html"), "w", encoding="utf-8").write(capture(slug, p))
    print("ok")
