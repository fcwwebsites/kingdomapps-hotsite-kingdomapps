#!/usr/bin/env python3
"""Generates the Kingdom Kids hotsite pages (kids/en, kids/es, kids/pt and the language chooser)."""
import html, os, sys

ROOT = sys.argv[1]  # path to the repo's kids/ folder
BASE = "https://kingdomapps.net/kids/"

ETSY = "https://www.etsy.com/listing/"
AMZ = "https://www.amazon.com/dp/"
LINKS = {
    "lp_en": ETSY + "4636957310", "lp_es": ETSY + "4636976813", "lp_bi": ETSY + "4636980054",
    "xm_en": ETSY + "4638303528", "xm_es": ETSY + "4638306337", "xm_bi": ETSY + "4638308122",
    "fa_en": ETSY + "4640358161", "fa_es": ETSY + "4640358267", "fa_bi": ETSY + "4640350524",
    "ea_en": ETSY + "4651475150", "ea_es": ETSY + "4651476636", "ea_bi": ETSY + "4651478122",
    "eap_en": ETSY + "4651499325", "eap_es": ETSY + "4651491738",
    "eal_en": ETSY + "4651492648", "eal_es": ETSY + "4651493390",
    "col_lp_en": ETSY + "4651495763", "col_lp_es": ETSY + "4651496635",
    "col_fa_en": ETSY + "4651497565", "col_fa_es": ETSY + "4651489860",
    "col_pc_en": ETSY + "4652886392", "col_pc_es": ETSY + "4652893063",
    "book_en": AMZ + "B0HW6PQPN4", "book_es": AMZ + "B0HW66P2W2",
    "bookfa_en": AMZ + "B0HXHGQVX1", "bookfa_es": AMZ + "B0HXVLSKHZ",
    "lpp_en": ETSY + "4653142523", "lpp_es": ETSY + "4653137372",
    "fu_en": ETSY + "4653144639", "fu_es": ETSY + "4653145477",
    "fap_en": ETSY + "4653146273", "fap_es": ETSY + "4653147061",
    "ft_en": ETSY + "4653147939", "ft_es": ETSY + "4653142560",
    "vp_ppn": "pai-nosso-paginas-de-colorir/", "hm_ppn": "https://pay.hotmart.com/U109338943L",
    "vp_lpn": "licao-perdoa-nos/", "hm_lpn": "https://pay.hotmart.com/D109339069I",
    "vp_pfa": "familia-paginas-de-colorir/", "hm_pfa": "https://pay.hotmart.com/E109339084Q",
    "vp_lfa": "licao-o-time-familia/", "hm_lfa": "https://pay.hotmart.com/T109339103X",
    "hm_pn_colorir": "https://pay.hotmart.com/D109034180M",
    "hm_fa_colorir": "https://pay.hotmart.com/D109036759E",
    "hm_kit_colorir": "https://pay.hotmart.com/S109036872Q",
    "vp_pn": "pai-nosso/",
    "vp_fa": "familia/",
    "vp_kit": "kit-livros-de-colorir/",
    "vp_lpa": "pascoa/", "hm_lpa": "https://pay.hotmart.com/K109333826E",
    "vp_spn": "serie-pai-nosso/", "hm_spn": "https://pay.hotmart.com/Y109034209M",
    "vp_sfa": "serie-familia/", "hm_sfa": "https://pay.hotmart.com/H109036575Q",
    "vp_spa": "serie-pascoa/", "hm_spa": "https://pay.hotmart.com/H109275642A",
    "vp_sna": "serie-natal/", "hm_sna": "https://pay.hotmart.com/K109333887T",
    "vp_ppa": "pascoa-paginas-de-colorir/", "hm_ppa": "https://pay.hotmart.com/N109333851S",
    "vp_lic": "licao-ele-ressuscitou/", "hm_lic": "https://pay.hotmart.com/E109333873E",
    "ig_pt": "https://www.instagram.com/feijaocosta/",
    "shop": "https://kingdomkidsministry.etsy.com",
    "ig": "https://www.instagram.com/kingdom.kids.ministry/",
    "pin": "https://www.pinterest.com/kingdomkidsministry/",
}

GA = """<script src="https://id.kingdomapps.net/analytics.js" data-app="kids" defer></script>"""

TAIL_JS = """<script>
(function(){
  var lang=document.documentElement.lang.slice(0,2);
  document.querySelectorAll('.langs a').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('kk-lang',a.dataset.l);}catch(e){}});});
  try{localStorage.setItem('kk-lang',lang);}catch(e){}
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]'); if(!a||a.host===location.host)return;
    var store=/amazon\\./.test(a.host)?'amazon':/etsy\\./.test(a.host)?'etsy':/hotmart|kiwify/.test(a.host)?'br_checkout':a.host;
    try{gtag('event','click_store',{store:store,link_url:a.href,page_lang:lang,page:'hotsite'});}catch(err){}
  },true);
})();
</script>"""

def hreflangs():
    out = [f'<link rel="alternate" hreflang="{l}" href="{BASE}{l}/" />' for l in ("en", "es", "pt")]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}" />')
    return "\n".join(out)

def btn(label, href=None, cls=""):
    if not href:
        return f'<span class="btn off" aria-disabled="true">{label}</span>'
    return f'<a class="btn {cls}" href="{href}" target="_blank" rel="noopener">{label}</a>'

T = {
 "en": dict(
  html_lang="en", locale="en_US",
  title="Kingdom Kids · Printable Bible lessons & coloring books for kids 4–12",
  desc="Ready-to-print Bible series for kids 4–12: The True Easter, The Lord's Prayer, Family: God's Gift and The True Christmas. Guide, activities for 3 age groups, coloring pages and family devotionals. Plus single lessons, coloring pages and Bible coloring books.",
  nav=("Lessons", "Coloring books", "How it works", "About"),
  h1="Bible lessons kids <em>love</em>",
  lead="Ready-to-print Bible series for kids 4–12, for children's ministry, homeschool and family devotions. In English and Spanish.",
  cta=("See the lessons", "Coloring books"),
  chips=("⛪ Children's ministry", "🏠 Homeschool", "👨‍👩‍👧 Family devotions", "🖨️ Instant PDF"),
  hero_alt="A family reading the Bible and singing together in the living room",
  les_h="Printable Bible series",
  les_sub="Each series is one PDF: a guide for whoever teaches, activities for 3 age groups (4–6, 7–9, 10–12), coloring pages and family devotionals.",
  series=[
   ("easter.jpg", "The True Easter", "6 lessons · ages 4–12", "From Eden to the empty tomb and the promise that Jesus will come back: the whole Easter story.", [("Buy on Etsy", "ea_en", ""), ("Bilingual EN + ES", "ea_bi", "g")]),
   ("easter-lesson.jpg", "He Is Risen! · single lesson", "1 lesson · ages 4–12", "The Easter Sunday lesson from the series, on its own and ready to teach.", [("Buy on Etsy", "eal_en", "")]),
   ("easter-pages.jpg", "Easter coloring & activity pages", "12 pages · ages 4–9", "Six Easter Bible stories in coloring pages and activities.", [("Buy on Etsy", "eap_en", "")]),
   ("lords-prayer.jpg", "The Lord's Prayer", "10 lessons · ages 4–12", "Teach kids to pray the way Jesus taught, one line of the prayer at a time.", [("Buy on Etsy", "lp_en", ""), ("Bilingual EN + ES", "lp_bi", "g")]),
   ("forgive-us.jpg", "Forgive Us · single lesson", "1 lesson · ages 4–12", "The Lord's Prayer lesson on forgiveness, on its own and ready to teach.", [("Buy on Etsy", "fu_en", "")]),
   ("lords-prayer-pages.jpg", "Lord's Prayer coloring & activity pages", "20 pages · ages 4–9", "One line of the prayer on each page, from “Our Father” to “Amen”.", [("Buy on Etsy", "lpp_en", "")]),
   ("christmas.jpg", "The True Christmas", "5 lessons · ages 4–12", "The star, the manger, the gift, the angel and the party: every Christmas symbol points to Jesus.", [("Buy on Etsy", "xm_en", ""), ("Bilingual EN + ES", "xm_bi", "g")]),
   ("family.jpg", "Family: God's Gift", "6 lessons · ages 4–12", "From the first family in Eden to God's big family in Jesus.", [("Buy on Etsy", "fa_en", ""), ("Bilingual EN + ES", "fa_bi", "g")]),
   ("family-team.jpg", "The Family Team · single lesson", "1 lesson · ages 4–12", "Everyone has a part on God's family team, and obeying is a way to love.", [("Buy on Etsy", "ft_en", "")]),
   ("family-pages.jpg", "Family coloring & activity pages", "12 pages · ages 4–9", "Six Bible themes about God's plan for the family, to color and play.", [("Buy on Etsy", "fap_en", "")]),
  ],
  shop="See the whole Etsy shop →",
  books_h="Bible coloring books",
  books_sub="Printed and shipped by Amazon. No printer needed.",
  books=[
   ("book-en.jpg", "The Lord's Prayer", "Bible coloring book for kids · English", "Buy on Amazon", "book_en"),
   ("book-es.jpg", "El Padre Nuestro", "Spanish edition", "Buy on Amazon", "book_es"),
   ("book-familia-en.jpg", "Family: God's Gift", "Bible coloring book for kids · English", "Buy on Amazon", "bookfa_en"),
   ("book-familia-es.jpg", "Familia: Regalo de Dios", "Spanish edition", "Buy on Amazon", "bookfa_es"),
  ],
  pdf_h="Prefer to print at home?",
  pdf_sub="The same coloring books as an instant PDF on Etsy.",
  pdf=[
   ("coloring-pc.jpg", "The True Easter", "Coloring book PDF · ages 4–12", "12 coloring pages and 6 activity pages, from Eden to the empty tomb.", [("English", "col_pc_en", ""), ("Español", "col_pc_es", "r")]),
   ("coloring-lp.jpg", "The Lord's Prayer", "Coloring book PDF · ages 4–12", "One line of the prayer Jesus taught in each lesson, to color, complete and pray.", [("English", "col_lp_en", ""), ("Español", "col_lp_es", "r")]),
   ("coloring-fa.jpg", "Family: God's Gift", "Coloring book PDF · ages 4–12", "From the first family in Eden to God's big family in Jesus.", [("English", "col_fa_en", ""), ("Español", "col_fa_es", "r")]),
  ],
  how_h="How it works",
  steps=[("Choose", "Pick a series and your language: English, Spanish or both."), ("Download", "The PDF arrives right after purchase. Nothing ships, nothing to wait for."), ("Print and teach", "Print the pages you need and teach at church or at home.")],
  about_h="Who we are",
  about="Kingdom Kids is made by Feijão and Suzana Costa, children's pastors in São Paulo, Brazil. Every series comes from real ministry with kids, illustrated with a diverse crew of characters children can see themselves in.",
  about_alt="Kids holding hands in a prayer circle",
  foot="Bible lessons for kids, in English, Spanish and Portuguese.",
  quick="Quick links",
 ),
 "es": dict(
  html_lang="es", locale="es_ES",
  title="Kingdom Kids · Lecciones bíblicas imprimibles y libros para colorear para niños de 4 a 12 años",
  desc="Series bíblicas listas para imprimir para niños de 4 a 12 años: La Verdadera Pascua, El Padre Nuestro, Familia: Regalo de Dios y La Verdadera Navidad. Guía, actividades para 3 edades, dibujos para colorear y devocionales familiares. Y lecciones sueltas, dibujos y libros bíblicos para colorear.",
  nav=("Lecciones", "Libros para colorear", "Cómo funciona", "Quiénes somos"),
  h1="Lecciones bíblicas que los niños <em>aman</em>",
  lead="Series bíblicas listas para imprimir para niños de 4 a 12 años, para el ministerio infantil, la escuela en casa y el devocional en familia. En español e inglés.",
  cta=("Ver las lecciones", "Libros para colorear"),
  chips=("⛪ Ministerio infantil", "🏠 Escuela en casa", "👨‍👩‍👧 Devocional en familia", "🖨️ PDF inmediato"),
  hero_alt="Una familia leyendo la Biblia y cantando juntos en la sala",
  les_h="Series bíblicas imprimibles",
  les_sub="Cada serie es un PDF: guía para quien enseña, actividades para 3 edades (4–6, 7–9, 10–12), dibujos para colorear y devocionales familiares.",
  series=[
   ("easter-es.jpg", "La Verdadera Pascua", "6 lecciones · 4 a 12 años", "Del Edén a la tumba vacía y a la promesa de que Jesús volverá: toda la historia de la Pascua.", [("Comprar en Etsy", "ea_es", "r"), ("Bilingüe EN + ES", "ea_bi", "g")]),
   ("easter-lesson-es.jpg", "¡Ha resucitado! · lección suelta", "1 lección · 4 a 12 años", "La lección del domingo de Pascua de la serie, sola y lista para enseñar.", [("Comprar en Etsy", "eal_es", "r")]),
   ("easter-pages-es.jpg", "Pascua · dibujos y actividades", "12 páginas · 4 a 9 años", "Seis historias bíblicas de la Pascua en dibujos para colorear y actividades.", [("Comprar en Etsy", "eap_es", "r")]),
   ("lords-prayer-es.jpg", "El Padre Nuestro", "10 lecciones · 4 a 12 años", "Enseña a los niños a orar como Jesús enseñó, una frase de la oración a la vez.", [("Comprar en Etsy", "lp_es", "r"), ("Bilingüe EN + ES", "lp_bi", "g")]),
   ("forgive-us-es.jpg", "Perdónanos · lección suelta", "1 lección · 4 a 12 años", "La lección del Padre Nuestro sobre el perdón, sola y lista para enseñar.", [("Comprar en Etsy", "fu_es", "r")]),
   ("lords-prayer-pages-es.jpg", "Padre Nuestro · dibujos y actividades", "20 páginas · 4 a 9 años", "Una frase de la oración en cada página, del “Padre nuestro” al “Amén”.", [("Comprar en Etsy", "lpp_es", "r")]),
   ("christmas-es.jpg", "La Verdadera Navidad", "5 lecciones · 4 a 12 años", "La estrella, el pesebre, el regalo, el ángel y la fiesta: cada símbolo de la Navidad lleva a Jesús.", [("Comprar en Etsy", "xm_es", "r"), ("Bilingüe EN + ES", "xm_bi", "g")]),
   ("family-es.jpg", "Familia: Regalo de Dios", "6 lecciones · 4 a 12 años", "Desde la primera familia en el Edén hasta la gran familia de Dios en Jesús.", [("Comprar en Etsy", "fa_es", "r"), ("Bilingüe EN + ES", "fa_bi", "g")]),
   ("family-team-es.jpg", "El equipo familia · lección suelta", "1 lección · 4 a 12 años", "Cada uno tiene su lugar en el equipo de la familia, y obedecer es una forma de amar.", [("Comprar en Etsy", "ft_es", "r")]),
   ("family-pages-es.jpg", "Familia · dibujos y actividades", "12 páginas · 4 a 9 años", "Seis temas bíblicos sobre el plan de Dios para la familia, para colorear y jugar.", [("Comprar en Etsy", "fap_es", "r")]),
  ],
  shop="Ver toda la tienda en Etsy →",
  books_h="Libros bíblicos para colorear",
  books_sub="Impresos y enviados por Amazon. No necesitas impresora.",
  books=[
   ("book-es.jpg", "El Padre Nuestro", "Libro bíblico para colorear · español", "Comprar en Amazon", "book_es"),
   ("book-en.jpg", "The Lord's Prayer", "Edición en inglés", "Comprar en Amazon", "book_en"),
   ("book-familia-es.jpg", "Familia: Regalo de Dios", "Libro bíblico para colorear · español", "Comprar en Amazon", "bookfa_es"),
   ("book-familia-en.jpg", "Family: God's Gift", "Edición en inglés", "Comprar en Amazon", "bookfa_en"),
  ],
  pdf_h="¿Prefieres imprimir en casa?",
  pdf_sub="Los mismos libros para colorear en PDF de descarga inmediata en Etsy.",
  pdf=[
   ("coloring-pc-es.jpg", "La Verdadera Pascua", "Libro para colorear en PDF · 4 a 12 años", "12 dibujos para colorear y 6 actividades, del Edén a la tumba vacía.", [("Español", "col_pc_es", "r"), ("English", "col_pc_en", "")]),
   ("coloring-lp-es.jpg", "El Padre Nuestro", "Libro para colorear en PDF · 4 a 12 años", "Una frase de la oración que Jesús enseñó en cada lección, para colorear, completar y orar.", [("Español", "col_lp_es", "r"), ("English", "col_lp_en", "")]),
   ("coloring-fa-es.jpg", "Familia: Regalo de Dios", "Libro para colorear en PDF · 4 a 12 años", "Desde la primera familia en el Edén hasta la gran familia de Dios en Jesús.", [("Español", "col_fa_es", "r"), ("English", "col_fa_en", "")]),
  ],
  how_h="Cómo funciona",
  steps=[("Elige", "Escoge una serie y tu idioma: español, inglés o los dos."), ("Descarga", "El PDF llega justo después de la compra. Sin envíos, sin esperas."), ("Imprime y enseña", "Imprime las páginas que necesites y enseña en la iglesia o en casa.")],
  about_h="Quiénes somos",
  about="Kingdom Kids es hecho por Feijão y Suzana Costa, pastores del ministerio infantil en São Paulo, Brasil. Cada serie nace del ministerio real con niños, ilustrada con un grupo diverso de personajes en los que los niños pueden verse.",
  about_alt="Niños tomados de la mano en un círculo de oración",
  foot="Lecciones bíblicas para niños, en español, inglés y portugués.",
  quick="Enlaces rápidos",
 ),
 "pt": dict(
  html_lang="pt-BR", locale="pt_BR",
  title="Kingdom Kids · Livros de colorir bíblicos e séries bíblicas para crianças de 4 a 12 anos",
  desc="Livros de colorir bíblicos para as famílias e séries bíblicas completas para o ministério infantil, para crianças de 4 a 12 anos. O Pai Nosso, Família, Presente de Deus, A Verdadeira Páscoa e O Verdadeiro Natal. PDF para imprimir.",
  nav=("Para famílias", "Para o ministério", "Como funciona", "Quem somos"),
  h1="A Bíblia de um jeito que as crianças <em>amam</em>",
  lead="Livros de colorir para as famílias e séries bíblicas completas para o ministério infantil. Para crianças de 4 a 12 anos, em PDF para imprimir.",
  cta=("Para famílias", "Para o ministério"),
  cta_href=("#familias", "#ministerio"),
  chips=("👨‍👩‍👧 Em família", "⛪ Ministério infantil", "✏️ Livros de colorir", "🖨️ PDF para imprimir"),
  hero_alt="Uma família lendo a Bíblia e cantando junta na sala",
  fam_h="Para famílias",
  fam_sub="Livros bíblicos de colorir: em cada lição, um versículo, uma ideia simples, um desenho para colorir e atividades com espaço para a criança escrever a sua oração. PDF em A4 para imprimir em casa.",
  fam=[
   ("book-pt.jpg", "O Pai Nosso", "Livro de colorir · 10 lições · 4 a 12 anos", "Uma frase da oração que Jesus ensinou em cada lição, para colorir, completar e orar.", [("Ver por dentro", "vp_pn", "w"), ("Comprar · R$ 14,90", "hm_pn_colorir", "y")]),
   ("book-familia-pt.jpg", "Família, Presente de Deus", "Livro de colorir · 6 lições · 4 a 12 anos", "Da primeira família, no Éden, à grande família de Deus em Jesus.", [("Ver por dentro", "vp_fa", "w"), ("Comprar · R$ 12,90", "hm_fa_colorir", "y")]),
   ("book-pascoa-pt.jpg", "A Verdadeira Páscoa", "Livro de colorir · 6 lições · 4 a 12 anos", "Toda a história da Páscoa para colorir, do Éden ao túmulo vazio e à volta de Jesus.", [("Ver por dentro", "vp_lpa", "w"), ("Comprar · R$ 12,90", "hm_lpa", "y")]),
   ("book-kit-pt.jpg", "Kit com os 2 livros", "Livro de colorir · 16 lições · 4 a 12 anos", "O Pai Nosso + Família, Presente de Deus juntos, por um preço menor.", [("Ver por dentro", "vp_kit", "w"), ("Comprar · R$ 22,90", "hm_kit_colorir", "g")]),
  ],
  les_h="Para o ministério infantil",
  les_sub="Séries completas para quem ministra: guia da ministração, atividades para 3 faixas etárias (4–6, 7–9, 10–12), desenhos para colorir e devocionais para as famílias levarem para casa.",
  series=[
   ("lords-prayer-pt.jpg", "O Pai Nosso", "10 lições · 4 a 12 anos", "Ensine as crianças a orar como Jesus ensinou, uma frase da oração de cada vez.", [("Ver a série", "vp_spn", "w"), ("Comprar · R$ 19,90", "hm_spn", "y")]),
   ("lords-prayer-lesson-pt.jpg", "Perdoa-nos · lição avulsa", "1 lição · 4 a 12 anos", "A lição do Pai Nosso sobre o perdão, sozinha, pronta para ministrar.", [("Ver por dentro", "vp_lpn", "w"), ("Comprar · R$ 7,90", "hm_lpn", "y")]),
   ("lords-prayer-pages-pt.jpg", "O Pai Nosso · páginas de colorir", "20 páginas · 4 a 9 anos", "Uma frase da oração em cada página, do “Pai nosso” ao “Amém”.", [("Ver por dentro", "vp_ppn", "w"), ("Comprar · R$ 7,90", "hm_ppn", "y")]),
   ("family-pt.jpg", "Família, Presente de Deus", "6 lições · 4 a 12 anos", "Da primeira família, no Éden, à grande família de Deus em Jesus.", [("Ver a série", "vp_sfa", "w"), ("Comprar · R$ 19,90", "hm_sfa", "y")]),
   ("family-lesson-pt.jpg", "O Time Família · lição avulsa", "1 lição · 4 a 12 anos", "Cada um tem seu papel no time da família, e obedecer é uma forma de amar.", [("Ver por dentro", "vp_lfa", "w"), ("Comprar · R$ 7,90", "hm_lfa", "y")]),
   ("family-pages-pt.jpg", "Família · páginas de colorir", "12 páginas · 4 a 9 anos", "Seis temas bíblicos sobre o plano de Deus para a família, para colorir e brincar.", [("Ver por dentro", "vp_pfa", "w"), ("Comprar · R$ 7,90", "hm_pfa", "y")]),
   ("easter-pt.jpg", "A Verdadeira Páscoa", "6 lições · 4 a 12 anos", "Do Éden ao túmulo vazio e à volta de Jesus: a história inteira da Páscoa.", [("Ver a série", "vp_spa", "w"), ("Comprar · R$ 19,90", "hm_spa", "y")]),
   ("christmas-pt.jpg", "O Verdadeiro Natal", "5 lições · 4 a 12 anos", "A estrela, a manjedoura, o presente, o anjo e a festa: cada símbolo do Natal aponta para Jesus.", [("Ver a série", "vp_sna", "w"), ("Comprar · R$ 19,90", "hm_sna", "y")]),
   ("easter-lesson-pt.jpg", "Ele Ressuscitou! · lição avulsa", "1 lição · 4 a 12 anos", "A lição de Páscoa da série, sozinha, pronta para o domingo de Páscoa.", [("Ver por dentro", "vp_lic", "w"), ("Comprar · R$ 7,90", "hm_lic", "y")]),
   ("easter-pages-pt.jpg", "Páscoa · páginas de colorir", "12 páginas · 4 a 9 anos", "Seis histórias da Páscoa em páginas para colorir e atividades.", [("Ver por dentro", "vp_ppa", "w"), ("Comprar · R$ 7,90", "hm_ppa", "y")]),
  ],
  shop=None,
  books=None,
  how_h="Como funciona",
  steps=[("Escolha", "Um livro de colorir para usar em casa ou uma série completa para o ministério."), ("Baixe", "O PDF chega logo depois da compra. Sem frete, sem espera."), ("Imprima e use", "Imprima as páginas que precisar e use em casa ou na igreja.")],
  about_h="Quem somos",
  about="A Kingdom Kids é feita por Feijão e Suzana Costa, pastores do ministério infantil em São Paulo. Cada série nasce do ministério real com crianças, ilustrada com uma turma diversa de personagens em que as crianças se reconhecem.",
  about_alt="Crianças de mãos dadas numa roda de oração",
  foot="Séries bíblicas para crianças, em português, inglês e espanhol.",
  quick="Links rápidos",
 ),
}

def page(l):
    t = T[l]; e = html.escape
    langs = "".join(f'<a href="../{k}/" data-l="{k}" hreflang="{k}"{" aria-current=true" if k == l else ""}>{k.upper()}</a>' for k in ("pt", "en", "es"))
    def render_cards(items):
      out = []
      for img, name, meta, desc, bts in items:
        b = "".join(btn(lbl, LINKS.get(key) if key else None, cls) for lbl, key, cls in bts)
        out.append(f'''<article class="card"><div class="img"><img src="../img/{img}" alt="{e(name)}" loading="lazy" /></div>
<div class="body"><h3>{e(name)}</h3><div class="meta">{e(meta)}</div><p>{e(desc)}</p><div class="btns">{b}</div></div></article>''')
      return "".join(out)
    cards = []
    for img, name, meta, desc, bts in t["series"]:
        b = "".join(btn(lbl, LINKS.get(key) if key else None, cls) for lbl, key, cls in bts)
        cards.append(f'''<article class="card"><div class="img"><img src="../img/{img}" alt="{e(name)}" loading="lazy" /></div>
<div class="body"><h3>{e(name)}</h3><div class="meta">{e(meta)}</div><p>{e(desc)}</p><div class="btns">{b}</div></div></article>''')
    books = []
    for img, name, desc, lbl, key in (t["books"] or []):
        books.append(f'''<div class="book"><img src="../img/{img}" alt="{e(name)}" loading="lazy" /><h3>{e(name)}</h3><p>{e(desc)}</p>{btn(lbl, LINKS.get(key) if key else None, "y")}</div>''')
    steps = "".join(f'<div class="step"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["steps"])
    shop = f'<p style="text-align:center;margin:28px 0 0">{btn(t["shop"], LINKS["shop"], "w")}</p>' if t["shop"] else ""
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in t["chips"])
    n = t["nav"]
    ch = t.get("cta_href", ("#lessons", "#books"))
    fam = ""
    if t.get("fam"):
        fam = f'''<section class="block" id="familias"><div class="wrap">
  <h2>{e(t["fam_h"])}</h2>
  <p class="sub">{e(t["fam_sub"])}</p>
  <div class="grid{" two" if len(t["fam"])<3 else ""}">{render_cards(t["fam"])}</div>
</div></section>
'''
    pdf_sec = ""
    if t.get("pdf"):
        pdf_sec = f'<h3 style="margin-top:40px;text-align:center">{e(t["pdf_h"])}</h3><p class="sub" style="text-align:center">{e(t["pdf_sub"])}</p><div class="grid">{render_cards(t["pdf"])}</div>'
    books_sec = ""
    if t["books"]:
        books_sec = f'''<section class="block alt" id="books"><div class="wrap">
  <h2>{e(t["books_h"])}</h2>
  <p class="sub">{e(t["books_sub"])}</p>
  <div class="books">{"".join(books)}</div>
  {pdf_sec}
</div></section>
'''
    les_id = "ministerio" if t.get("fam") else "lessons"
    les_cls = "block alt" if t.get("fam") else "block"
    nav_ids = ("#familias", "#ministerio") if t.get("fam") else ("#lessons", "#books")
    return f'''<!DOCTYPE html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="theme-color" content="#F7B500" />
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}" />
<link rel="canonical" href="{BASE}{l}/" />
{hreflangs()}
<meta property="og:type" content="website" />
<meta property="og:locale" content="{t["locale"]}" />
<meta property="og:site_name" content="Kingdom Kids" />
<meta property="og:url" content="{BASE}{l}/" />
<meta property="og:title" content="{e(t["title"])}" />
<meta property="og:description" content="{e(t["desc"])}" />
<meta property="og:image" content="{BASE}img/hero.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="../img/logo.jpg" type="image/jpeg" />
<link rel="preload" href="../fonts/luckiest-guy.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="../assets/kids.css" />
{GA}
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="./"><img src="../img/logo.jpg" alt="" width="42" height="42" /><span>Kingdom Kids</span></a>
  <nav class="links"><a href="{nav_ids[0]}">{e(n[0])}</a><a href="{nav_ids[1]}">{e(n[1])}</a><a href="#how">{e(n[2])}</a><a href="#about">{e(n[3])}</a></nav>
  <div class="langs" aria-label="Language">{langs}</div>
</div></header>

<section class="hero"><div class="wrap">
  <div>
    <h1 class="display">{t["h1"]}</h1>
    <p class="lead">{e(t["lead"])}</p>
    <div class="btns"><a class="btn y" href="{ch[0]}">{e(t["cta"][0])}</a><a class="btn w" href="{ch[1]}">{e(t["cta"][1])}</a></div>
    <div class="chips">{chips}</div>
  </div>
  <div class="pic"><img src="../img/hero.jpg" alt="{e(t["hero_alt"])}" width="1400" height="788" /></div>
</div></section>

{fam}<section class="{les_cls}" id="{les_id}"><div class="wrap">
  <h2>{e(t["les_h"])}</h2>
  <p class="sub">{e(t["les_sub"])}</p>
  <div class="grid">{"".join(cards)}</div>
  {shop}
</div></section>

{books_sec}
<section class="block" id="how"><div class="wrap">
  <h2>{e(t["how_h"])}</h2>
  <div class="steps" style="margin-top:20px">{steps}</div>
</div></section>

<section class="block alt" id="about"><div class="wrap about">
  <img src="../img/praying.jpg" alt="{e(t["about_alt"])}" />
  <div><h2>{e(t["about_h"])}</h2><p class="sub" style="margin:0">{e(t["about"])}</p></div>
</div></section>

<footer><div class="wrap">
  <div class="btns">{btn("@feijaocosta" if l == "pt" else "Instagram", LINKS["ig_pt"] if l == "pt" else LINKS["ig"], "r")}{btn("Pinterest", LINKS["pin"], "r")}<a class="btn w" href="../links/">{e(t["quick"])}</a></div>
  <p>{e(t["foot"])}<br />© <span id="y">2026</span> Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a> · <a href="https://kingdomapps.net/privacidade/" data-ka-cookies>Cookies</a></p>
</div></footer>
{TAIL_JS}
</body>
</html>
'''

CHOOSER = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="theme-color" content="#F7B500" />
<title>Kingdom Kids · Bible lessons for kids · Lecciones bíblicas · Séries bíblicas</title>
<meta name="description" content="Printable Bible lessons and coloring books for kids 4–12 in English, Spanish and Portuguese." />
<link rel="canonical" href="{BASE}" />
{hreflangs()}
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Kingdom Kids" />
<meta property="og:url" content="{BASE}" />
<meta property="og:title" content="Kingdom Kids" />
<meta property="og:description" content="Printable Bible lessons and coloring books for kids 4–12 · English · Español · Português" />
<meta property="og:image" content="{BASE}img/hero.jpg" />
<link rel="icon" href="img/logo.jpg" type="image/jpeg" />
<script>
(function(){{
  var p=new URLSearchParams(location.search).get('lang'), l=null;
  if(p==='stay')return;
  try{{l=localStorage.getItem('kk-lang');}}catch(e){{}}
  if(p==='en'||p==='es'||p==='pt')l=p;
  if(!l){{var n=(navigator.language||'en').toLowerCase();l=n.indexOf('pt')===0?'pt':n.indexOf('es')===0?'es':'en';}}
  location.replace(l+'/'+location.hash);
}})();
</script>
<link rel="stylesheet" href="assets/kids.css" />
<style>@font-face{{font-family:"Luckiest Guy";src:url(fonts/luckiest-guy.woff2) format("woff2")}}@font-face{{font-family:Outfit;font-weight:700;src:url(fonts/outfit-latin-700-normal.woff2) format("woff2")}}</style>
{GA}
</head>
<body>
<main class="chooser"><div>
  <img class="logo" src="img/logo.jpg" alt="Kingdom Kids" />
  <h1 class="display">Kingdom Kids</h1>
  <p>Bible lessons for kids · Lecciones bíblicas para niños · Séries bíblicas para crianças</p>
  <div class="btns">
    <a class="btn y" href="en/" onclick="try{{localStorage.setItem('kk-lang','en')}}catch(e){{}}">🇺🇸 English</a>
    <a class="btn r" href="es/" onclick="try{{localStorage.setItem('kk-lang','es')}}catch(e){{}}">🇪🇸 Español</a>
    <a class="btn g" href="pt/" onclick="try{{localStorage.setItem('kk-lang','pt')}}catch(e){{}}">🇧🇷 Português</a>
  </div>
</div></main>
</body>
</html>
'''

for l in ("en", "es", "pt"):
    os.makedirs(os.path.join(ROOT, l), exist_ok=True)
    open(os.path.join(ROOT, l, "index.html"), "w").write(page(l))
open(os.path.join(ROOT, "index.html"), "w").write(CHOOSER)
print("ok")
