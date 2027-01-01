#!/usr/bin/env python3
"""Páginas de vendas (PT) dos livros de colorir Kingdom Kids.

Gera kids/pt/<slug>/index.html. Cada página é associada como "página externa"
do produto na Hotmart, então o link go.hotmart.com/... abre aqui.
Uso: python3 kids/vendas.py kids
"""
import os, sys
from html import escape as e
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo import product_ld

BASE = "https://kingdomapps.net/kids/"
PAY = {
    "pn": "https://pay.hotmart.com/D109034180M",
    "fa": "https://pay.hotmart.com/D109036759E",
    "kit": "https://pay.hotmart.com/S109036872Q",
}
GA = """<script src="https://id.kingdomapps.net/analytics.js" data-app="kids" defer></script>"""

PN_LESSONS = [
    ("Deus é o meu Pai", "“Pai nosso, que estás nos céus!”"),
    ("O nome de Deus é santo", "“Santificado seja o teu nome.”"),
    ("Venha o teu Reino", "“Venha o teu reino.”"),
    ("Seja feita a tua vontade", "“Seja feita a tua vontade…”"),
    ("O pão nosso de cada dia", "“Dá-nos hoje o pão nosso de cada dia.”"),
    ("Perdoar e ser perdoado", "“Perdoa as nossas ofensas…”"),
    ("Não nos deixes cair em tentação", "“E não nos deixes cair em tentação…”"),
    ("Teu é o Reino", "“…pois teu é o reino, o poder e a glória…”"),
    ("Amém", "“…para sempre. Amém.”"),
    ("Vocês, orem assim", "Jesus nos ensinou a orar"),
]
FA_LESSONS = [
    ("A primeira família", "Adão e Eva no Éden · Gênesis 2–4"),
    ("O time família", "Honrar pai e mãe · Êxodo 20:12"),
    ("Família abençoada", "A casa de Obede-Edom · 2 Samuel 6:11"),
    ("Deus cuida da família", "O azeite da viúva · 2 Reis 4:1–7"),
    ("Cuidando da família", "Ajudar em casa · 1 Timóteo 5:4"),
    ("Família além do sangue", "A família de Deus · João 1:12"),
]

PRODUCTS = {
    "pai-nosso": dict(
        key="pn", pay=PAY["pn"], price="14,90", cover="book-pt.jpg",
        title="O Pai Nosso · Livro bíblico de colorir para crianças",
        desc="10 lições para seu filho aprender a orar como Jesus ensinou: lê junto, pinta, brinca e escreve a própria oração. PDF A4 para imprimir em casa. De 4 a 12 anos.",
        h1="Ensine seu filho a <em>orar</em> como Jesus ensinou",
        lead="Um livro bíblico de colorir com 10 lições sobre o Pai Nosso. Em cada lição, vocês leem juntos, a criança pinta, brinca com a palavra e escreve a própria oração.",
        chips=["4 a 12 anos", "10 lições", "34 páginas A4", "Imprime em casa"],
        pain_h="Falar de Deus em casa pode ser simples",
        pain="Muitos pais querem ensinar a fé aos filhos, mas não sabem por onde começar, ou acham que precisam de muito tempo e preparo. Este livro faz o roteiro por você: cada lição pega uma frase do Pai Nosso e transforma numa conversa curta, num desenho e numa oração da criança.",
        steps=[("pn-licao.jpg", "1. Leiam juntos", "A frase do Pai Nosso, um versículo para memorizar e uma ideia simples, em linguagem de criança."),
               ("pn-pinte.jpg", "2. Pinte o desenho", "Um desenho grande para colorir, com a frase da lição escrita em letras para pintar."),
               ("pn-ore.jpg", "3. Ore e brinque", "Cobrir a palavra, completar o versículo e escrever a própria oração.")],
        gallery=[f"pn-g{i}.jpg" for i in range(1, 9)], gal_h="Alguns dos 10 desenhos",
        mock="pn-hero.jpg",
        inside_h="As 10 lições", lessons=PN_LESSONS,
        inside_extra=["Capa e página “Este livro é de…” para a criança escrever o nome", "10 desenhos grandes para colorir", "10 páginas de atividades e oração"],
        upsell=True,
    ),
    "familia": dict(
        key="fa", pay=PAY["fa"], price="12,90", cover="book-familia-pt.jpg",
        title="Família, Presente de Deus · Livro bíblico de colorir para crianças",
        desc="6 histórias bíblicas sobre a família para seu filho ler, pintar e orar. 12 desenhos, atividades e oração. PDF A4 para imprimir em casa. De 4 a 12 anos.",
        h1="Mostre ao seu filho que a família é <em>ideia de Deus</em>",
        lead="Um livro bíblico de colorir com 6 lições sobre a família, do Éden até a grande família de Deus. Cada lição tem a história, uma cena e um desenho para pintar, atividades e uma oração.",
        chips=["4 a 12 anos", "6 lições", "12 desenhos", "Imprime em casa"],
        pain_h="Um jeito leve de conversar sobre a sua casa",
        pain="Obedecer, ajudar em casa, perdoar, cuidar um do outro: são conversas que todo pai e mãe quer ter, mas que nem sempre saem bem no meio da correria. Aqui elas partem de histórias da Bíblia e viram desenho, brincadeira e oração.",
        steps=[("fa-licao.jpg", "1. A história bíblica", "Uma história curta, um versículo para memorizar e a grande ideia da lição."),
               ("fa-cena.jpg", "2. Pinte a cena", "Uma cena da história para colorir, com a turma Kingdom Kids escondida para a criança encontrar."),
               ("fa-pinte.jpg", "3. Pinte o desenho", "Um segundo desenho com a frase da lição em letras para pintar."),
               ("fa-ore.jpg", "4. Ore e brinque", "Cobrir a palavra, completar o versículo e escrever uma oração pela família.")],
        gallery=[f"fa-g{i}.jpg" for i in range(1, 9)], gal_h="Alguns dos 12 desenhos",
        mock="fa-hero.jpg",
        inside_h="As 6 lições", lessons=FA_LESSONS,
        inside_extra=["Capa e página “Este livro é de…” para a criança escrever o nome", "6 cenas + 6 desenhos para colorir", "6 páginas de atividades e oração"],
        upsell=True,
    ),
    "kit-livros-de-colorir": dict(
        key="kit", pay=PAY["kit"], price="22,90", cover="book-kit-pt.jpg",
        title="Kit 2 livros bíblicos de colorir · O Pai Nosso + Família, Presente de Deus",
        desc="Os dois livros bíblicos de colorir da Kingdom Kids juntos: 16 lições, 22 desenhos, atividades e oração. PDF A4 para imprimir em casa. De 4 a 12 anos.",
        h1="Os 2 livros juntos, <em>por menos</em>",
        lead="O Pai Nosso + Família, Presente de Deus: 16 lições para seu filho aprender a orar e descobrir que a família é ideia de Deus, lendo, pintando e brincando.",
        chips=["4 a 12 anos", "16 lições", "22 desenhos", "Imprime em casa"],
        pain_h="Semanas de conversas sobre fé, prontas",
        pain="Com os dois livros você tem 16 lições: uma por dia durante mais de duas semanas, ou uma por semana durante quatro meses. Todas terminam com a criança orando com as próprias palavras.",
        steps=[("pn-licao.jpg", "Leiam juntos", "Cada lição começa com a Bíblia: a frase ou história, um versículo e uma ideia simples."),
               ("fa-cena.jpg", "Pintem", "Cenas e desenhos grandes, com a frase da lição em letras para colorir."),
               ("pn-ore.jpg", "Orem e brinquem", "Atividades com a palavra e espaço para a criança escrever a própria oração.")],
        gallery=["pn-g1.jpg", "fa-g1.jpg", "pn-g4.jpg", "fa-g3.jpg", "pn-g5.jpg", "fa-g6.jpg", "pn-g8.jpg", "fa-g4.jpg"], gal_h="Alguns dos 22 desenhos",
        mock="kit-hero.jpg",
        inside_h="O que vem no kit", lessons=None,
        inside_extra=[],
        upsell=False,
    ),
}

FAQ = [
    ("É um livro impresso?", "Não. É um arquivo PDF em tamanho A4. Você recebe o acesso por e-mail logo depois da compra e imprime em casa ou numa gráfica."),
    ("Posso imprimir mais de uma vez?", "Pode. Imprima quantas vezes quiser para os seus filhos e para a sua família. Só não pode revender nem distribuir o arquivo."),
    ("Para que idade é?", "De 4 a 12 anos. Os menores pintam e fazem as atividades com ajuda; os maiores leem sozinhos e escrevem a própria oração."),
    ("Como recebo?", "A Hotmart envia o acesso para o seu e-mail. O PDF fica na área de membros, e você pode baixar quando quiser."),
    ("E se eu não gostar?", "Você tem 7 dias de garantia. Se não gostar, pede o reembolso pela própria Hotmart."),
]


def lessons_html(p):
    if p["lessons"] is None:
        def ol(items):
            return "".join(f"<li><b>{e(t)}</b></li>" for t, _ in items)
        return f'''<div class="kitbooks">
  <div class="kb"><img src="../../img/book-pt.jpg" alt="Capa do livro O Pai Nosso" width="600" height="600" /><h3>O Pai Nosso</h3><p>10 lições · 10 desenhos · 34 páginas</p><ol>{ol(PN_LESSONS)}</ol></div>
  <div class="kb"><img src="../../img/book-familia-pt.jpg" alt="Capa do livro Família, Presente de Deus" width="600" height="600" /><h3>Família, Presente de Deus</h3><p>6 lições · 12 desenhos · 28 páginas</p><ol>{ol(FA_LESSONS)}</ol></div>
</div>
<p class="save">Separados, os dois custam R$ 27,80. No kit, <b>R$ 22,90</b>.</p>'''
    lis = "".join(f"<li><b>{e(t)}</b><span>{e(s)}</span></li>" for t, s in p["lessons"])
    extra = "".join(f"<li>{e(x)}</li>" for x in p["inside_extra"])
    return f'<ol class="lessons">{lis}</ol><ul class="checks">{extra}</ul>'


def page(slug, p):
    key = p["key"]
    url = f"{BASE}pt/{slug}/"
    LD = product_ld(url, p["title"], p["desc"], f"{BASE}img/vendas/{p['mock']}", p["price"], p["pay"],
                    [("Kingdom Kids", f"{BASE}pt/"), ("Para famílias", f"{BASE}pt/#familias"), (p["title"].split(" · ")[0], url)])
    steps = "".join(f'<figure class="pg"><img src="../../img/vendas/{img}" alt="{e(h)}" loading="lazy" width="760" height="1075" /><figcaption><b>{e(h)}</b>{e(t)}</figcaption></figure>' for img, h, t in p["steps"])
    gal = "".join(f'<img src="../../img/vendas/{g}" alt="Desenho para colorir" loading="lazy" width="420" height="594" />' for g in p["gallery"])
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in p["chips"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    buy = f'<a class="btn g big" href="{p["pay"]}">Quero o {"kit" if key=="kit" else "livro"} · R$ {p["price"]}</a>'
    upsell = ""
    if p["upsell"]:
        upsell = f'''<section class="block alt"><div class="wrap upsell">
  <img src="../../img/book-kit-pt.jpg" alt="Kit com os 2 livros de colorir" width="600" height="600" loading="lazy" />
  <div><h2>Leve os 2 livros por R$ 22,90</h2>
  <p class="sub">O Pai Nosso + Família, Presente de Deus no mesmo pacote: 16 lições e 22 desenhos. Separados, custariam R$ 27,80.</p>
  <div class="btns"><a class="btn y" href="{PAY["kit"]}">Quero o kit · R$ 22,90</a><a class="btn w" href="../kit-livros-de-colorir/">Ver o kit</a></div></div>
</div></section>'''
    sticky_label = "Comprar o kit" if key == "kit" else "Comprar"
    alts = ""
    if key == "kit":
        alts = f'''<div class="alts"><span>Prefere um livro só?</span>
<a href="../pai-nosso/"><img src="../../img/book-pt.jpg" alt="" width="60" height="78" /><b>O Pai Nosso</b><em>R$ 14,90</em></a>
<a href="../familia/"><img src="../../img/book-familia-pt.jpg" alt="" width="60" height="60" /><b>Família, Presente de Deus</b><em>R$ 12,90</em></a></div>'''
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="theme-color" content="#F7B500" />
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="product" />
<meta property="og:locale" content="pt_BR" />
<meta property="og:site_name" content="Kingdom Kids" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{e(p["title"])}" />
<meta property="og:description" content="{e(p["desc"])}" />
<meta property="og:image" content="{BASE}img/vendas/{p["mock"]}" />
<meta name="twitter:card" content="summary_large_image" />
{LD}
<link rel="icon" href="../../img/logo.jpg" type="image/jpeg" />
<link rel="preload" href="../../fonts/luckiest-guy.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="../../assets/kids.css" />
{GA}
</head>
<body class="sales">
<header class="nav"><div class="wrap">
  <a class="brand" href="../"><img src="../../img/logo.jpg" alt="" width="42" height="42" /><span>Kingdom Kids</span></a>
  <a class="btn g navbuy" href="{p["pay"]}">{sticky_label} · R$ {p["price"]}</a>
</div></header>

<section class="hero"><div class="wrap">
  <div>
    <h1 class="display">{p["h1"]}</h1>
    <p class="lead">{e(p["lead"])}</p>
    <div class="pricebox"><div><span class="pr">R$ {p["price"]}</span><span class="pm">PDF para imprimir · acesso imediato</span></div>{buy}</div>
    {alts}<div class="chips">{chips}</div>
  </div>
  <div class="cover"><img src="../../img/{p["cover"]}" alt="{e(p["title"])}" width="600" height="600" /></div>
</div></section>

<section class="block alt"><div class="wrap narrow">
  <h2>{e(p["pain_h"])}</h2>
  <p class="sub">{e(p["pain"])}</p>
  <img class="mock" src="../../img/vendas/{p["mock"]}" alt="Páginas do livro" width="1200" height="900" loading="lazy" />
</div></section>

<section class="block"><div class="wrap">
  <h2>Veja como é cada lição</h2>
  <p class="sub">Páginas reais do livro. Cada lição cabe num momento curto em família.</p>
  <div class="pages n{len(p["steps"])}">{steps}</div>
</div></section>

<section class="block alt"><div class="wrap">
  <h2>{e(p["gal_h"])}</h2>
  <p class="sub">Traços grossos e desenhos grandes, fáceis de pintar com lápis de cor ou giz de cera.</p>
  <div class="gallery">{gal}</div>
</div></section>

<section class="block"><div class="wrap narrow">
  <h2>{e(p["inside_h"])}</h2>
  {lessons_html(p)}
  <div class="btns center">{buy}</div>
</div></section>

<section class="block alt" id="how"><div class="wrap">
  <h2>Como funciona</h2>
  <div class="steps" style="margin-top:20px">
    <div class="step"><h3>Compre pela Hotmart</h3><p>Pagamento por Pix, cartão ou boleto, em ambiente seguro.</p></div>
    <div class="step"><h3>Receba por e-mail</h3><p>O acesso chega na hora. Baixe o PDF no celular ou no computador.</p></div>
    <div class="step"><h3>Imprima e use</h3><p>Imprima em A4 quantas vezes quiser para os seus filhos. Uma lição por dia ou por semana.</p></div>
  </div>
</div></section>
{upsell}
<section class="block"><div class="wrap about">
  <img src="../../img/praying.jpg" alt="Criança orando" loading="lazy" />
  <div><h2>Quem fez</h2><p class="sub" style="margin:0">A Kingdom Kids é o projeto de Feijão e Suzana Costa, pastores do ministério infantil. Os livros nasceram das ministrações que eles fazem com as crianças na igreja e foram pensados para os pais continuarem a conversa em casa.</p></div>
</div></section>

<section class="block alt"><div class="wrap narrow">
  <h2>Perguntas frequentes</h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="block final"><div class="wrap narrow">
  <h2>Comece hoje a conversa</h2>
  <p class="sub">R$ {p["price"]} · PDF A4 · garantia de 7 dias</p>
  <div class="btns center">{buy}</div>
</div></section>

<footer><div class="wrap">
  <p><b>Garantia de 7 dias</b> pela Hotmart · Pagamento por Pix, cartão ou boleto</p>
  <p>Siga <a href="https://www.instagram.com/feijaocosta/" target="_blank" rel="noopener">@feijaocosta</a> no Instagram · <a href="../">Conheça todos os materiais da Kingdom Kids</a><br />© 2026 Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a> · <a href="https://kingdomapps.net/privacidade/" data-ka-cookies>Cookies</a></p>
</div></footer>
<div class="stickybuy"><span>R$ {p["price"]}</span><a class="btn g" href="{p["pay"]}">{sticky_label}</a></div>
<script>
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.host===location.host)return;
try{{gtag('event','click_store',{{store:'br_checkout',link_url:a.href,page_lang:'pt',page:'vendas-{slug}'}});}}catch(err){{}}}},true);
</script>
</body>
</html>
'''


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "kids"
    for slug, p in PRODUCTS.items():
        d = os.path.join(root, "pt", slug)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(slug, p))
    print("ok")
