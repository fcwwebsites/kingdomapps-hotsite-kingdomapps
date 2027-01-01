#!/usr/bin/env python3
"""Páginas de vendas (PT) das séries para o ministério infantil e dos produtos da Páscoa.

Gera kids/pt/<slug>/index.html. Cada página é ligada como "página externa"
do produto na Hotmart. Usa o mesmo visual das páginas dos livros (vendas.py).
Uso: python3 kids/series.py kids
"""
import os, sys
from html import escape as e
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo import product_ld

BASE = "https://kingdomapps.net/kids/"
GA = """<script src="https://id.kingdomapps.net/analytics.js" data-app="kids" defer></script>"""
IG = "https://www.instagram.com/feijaocosta/"
PAY = {
    "spn": "https://pay.hotmart.com/Y109034209M",
    "sfa": "https://pay.hotmart.com/H109036575Q",
    "spa": "https://pay.hotmart.com/H109275642A",
    "sna": "https://pay.hotmart.com/K109333887T",
    "lpa": "https://pay.hotmart.com/K109333826E",
    "ppa": "https://pay.hotmart.com/N109333851S",
    "lic": "https://pay.hotmart.com/E109333873E",
    "ppn": "https://pay.hotmart.com/U109338943L",
    "lpn": "https://pay.hotmart.com/D109339069I",
    "pfa": "https://pay.hotmart.com/E109339084Q",
    "lfa": "https://pay.hotmart.com/T109339103X",
}

# Página de captura (Hotmart Send) de cada amostra; gerada por amostra.py
SAMPLE_PAGE = {
    "kingdom-kids-serie-pai-nosso-licao-1-gratis.pdf": "serie-pai-nosso",
    "kingdom-kids-serie-familia-licao-1-gratis.pdf": "serie-familia",
    "kingdom-kids-serie-pascoa-licao-1-gratis.pdf": "serie-pascoa",
    "kingdom-kids-serie-natal-licao-1-gratis.pdf": "serie-natal",
}

SER_STEPS = lambda k: [
    (f"{k}-s1.jpg", "Capa da lição", "O tema, o versículo-chave e o resumo do que vem na lição."),
    (f"{k}-s2.jpg", "Guia de quem ministra", "Objetivo, versículos por idade, abertura, músicas, história de 8 minutos, convite e oração."),
    (f"{k}-s3.jpg", "Atividades por idade", "Uma página para 4 a 6 anos, outra para 7 a 9 e outra para 10 a 12."),
    (f"{k}-s4.jpg", "Devocional em família", "Ler, conversar, compartilhar e orar em casa durante a semana."),
]
SER_EXTRA = ["Boas-vindas, como usar e roteiro de 45 a 50 minutos",
             "Guia de 2 páginas para quem ministra em cada lição",
             "Atividades para 3 faixas etárias: 4–6, 7–9 e 10–12 anos",
             "Páginas para colorir e devocional em família em cada lição"]

PRODUCTS = {
    "serie-pai-nosso": dict(
        key="spn", kind="serie", price="19,90", cover="vendas/spn-cover.jpg",
        title="O Pai Nosso para Crianças · Série completa para o ministério infantil",
        desc="10 lições prontas para ensinar as crianças a orar como Jesus ensinou. Guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
        h1="Ensine as crianças a <em>orar</em> como Jesus ensinou",
        lead="Uma série completa com 10 lições sobre o Pai Nosso, uma frase da oração em cada lição. Tudo pronto para quem ministra: guia, história, atividades por idade e devocional para as famílias.",
        chips=["4 a 12 anos", "10 lições", "75 páginas", "Pronto para imprimir"],
        pain_h="Tudo pronto para a sua ministração",
        pain="Preparar uma ministração boa para crianças de idades diferentes leva tempo. Aqui cada lição já vem com o roteiro, a história, as perguntas, as atividades para três faixas etárias e um devocional para a família continuar em casa.",
        lessons=[("Deus é o meu Pai", "“Pai nosso, que estás nos céus!”"), ("O nome de Deus é santo", "“Santificado seja o teu nome.”"),
                 ("Venha o teu Reino", "“Venha o teu reino.”"), ("Seja feita a tua vontade", "“Seja feita a tua vontade…”"),
                 ("O pão nosso de cada dia", "“Dá-nos hoje o pão nosso de cada dia.”"), ("Perdoar e ser perdoado", "“Perdoa as nossas ofensas…”"),
                 ("Não nos deixes cair em tentação", "“E não nos deixes cair em tentação…”"), ("Teu é o Reino", "“…pois teu é o reino, o poder e a glória…”"),
                 ("Amém", "“…para sempre. Amém.”"), ("Vocês, orem assim", "Jesus nos ensinou a orar")],
        sample="kingdom-kids-serie-pai-nosso-licao-1-gratis.pdf", sample_lesson="Lição 1: Deus é o meu Pai",
        related=("../pai-nosso/", "Para as famílias: livro de colorir O Pai Nosso", "R$ 14,90"),
    ),
    "serie-familia": dict(
        key="sfa", kind="serie", price="19,90", cover="vendas/sfa-cover.jpg",
        title="Família, Presente de Deus · Série completa para o ministério infantil",
        desc="6 lições prontas sobre a família, do Éden à grande família de Deus. Guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
        h1="Mostre às crianças que a família é <em>ideia de Deus</em>",
        lead="Uma série completa com 6 lições bíblicas sobre a família. Tudo pronto para quem ministra: guia, história, atividades por idade e devocional para as famílias levarem para casa.",
        chips=["4 a 12 anos", "6 lições", "47 páginas", "Pronto para imprimir"],
        pain_h="Um tema que toca a casa de cada criança",
        pain="Obedecer, ajudar, perdoar e cuidar uns dos outros: as crianças aprendem na igreja e levam para casa. Cada lição parte de uma história da Bíblia e termina com um devocional para a família fazer junto.",
        lessons=[("A primeira família", "Adão e Eva no Éden · Gênesis 2–4"), ("O time família", "Honrar pai e mãe · Êxodo 20:12"),
                 ("Família abençoada", "A casa de Obede-Edom · 2 Samuel 6:11"), ("Deus cuida da família", "O azeite da viúva · 2 Reis 4:1–7"),
                 ("Cuidando da família", "Ajudar em casa · 1 Timóteo 5:4"), ("Família além do sangue", "A família de Deus · João 1:12")],
        sample="kingdom-kids-serie-familia-licao-1-gratis.pdf", sample_lesson="Lição 1: A primeira família",
        related=("../familia/", "Para as famílias: livro de colorir Família, Presente de Deus", "R$ 12,90"),
    ),
    "serie-pascoa": dict(
        key="spa", kind="serie", price="19,90", cover="vendas/spa-cover.jpg",
        title="A Verdadeira Páscoa · Série completa para o ministério infantil",
        desc="6 lições prontas que contam toda a história da Páscoa, do Éden ao túmulo vazio e à volta de Jesus. Guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
        h1="A Páscoa de verdade, do <em>Éden</em> ao túmulo vazio",
        lead="Uma série completa com 6 lições para as semanas antes da Páscoa. Tudo pronto para quem ministra: guia, história, atividades por idade e devocional para as famílias.",
        chips=["4 a 12 anos", "6 lições", "47 páginas", "Pronto para imprimir"],
        pain_h="Chegue à Páscoa com as crianças entendendo a cruz",
        pain="Coelho e chocolate ocupam o lugar da história mais importante da Bíblia. Esta série leva as crianças pela promessa de Deus, pela primeira Páscoa e pelo Cordeiro até a ressurreição de Jesus e a promessa da volta dele.",
        lessons=[("Por que existe a Páscoa?", "A desobediência e a promessa · Romanos 5:19"), ("A primeira Páscoa", "O sangue na porta · Êxodo 12"),
                 ("O Cordeiro de Deus", "Jesus, o Cordeiro perfeito · João 1:29"), ("Jesus celebra a Páscoa", "A última ceia · Lucas 22:7–20"),
                 ("Ele ressuscitou!", "O túmulo vazio · Lucas 24:6"), ("Ele voltará!", "A promessa de Jesus · João 14:3")],
        sample="kingdom-kids-serie-pascoa-licao-1-gratis.pdf", sample_lesson="Lição 1: Por que existe a Páscoa?",
        related=("../pascoa/", "Para as famílias: livro de colorir A Verdadeira Páscoa", "R$ 12,90"),
    ),
    "serie-natal": dict(
        key="sna", kind="serie", price="19,90", cover="vendas/sna-cover.jpg",
        title="O Verdadeiro Natal · Série completa para o ministério infantil",
        desc="5 lições prontas em que cada símbolo do Natal aponta para Jesus. Guia de quem ministra, atividades para 4 a 12 anos e devocional em família. PDF para imprimir.",
        h1="Cada símbolo do Natal aponta para <em>Jesus</em>",
        lead="Uma série completa com 5 lições: a estrela, a manjedoura, o presente, o anjo e a festa. Tudo pronto para quem ministra: guia, história, atividades por idade e devocional para as famílias.",
        chips=["4 a 12 anos", "5 lições", "40 páginas", "Pronto para imprimir"],
        pain_h="Um Natal com Jesus no centro",
        pain="Dezembro é corrido na igreja. Com esta série, as cinco semanas de Natal ficam prontas, e cada símbolo que as crianças veem na rua vira uma lembrança de quem Jesus é.",
        lessons=[("A estrela", "Os magos seguem a estrela · Mateus 2:2"), ("A manjedoura", "Jesus se fez humilde · Filipenses 2:7"),
                 ("O presente", "O maior presente de Deus · João 3:16"), ("O anjo", "A boa notícia aos pastores · Lucas 2:11"),
                 ("A festa", "Alegria no céu e na terra · Lucas 2:10")],
        sample="kingdom-kids-serie-natal-licao-1-gratis.pdf", sample_lesson="Lição 1: A estrela",
        related=None,
    ),
    "pascoa": dict(
        key="lpa", kind="livro", price="12,90", cover="vendas/lpa-cover.jpg",
        title="A Verdadeira Páscoa · Livro bíblico de colorir para crianças",
        desc="6 histórias da Páscoa para seu filho ler, pintar e orar, do Éden ao túmulo vazio. 12 desenhos, atividades e oração. PDF A4 para imprimir em casa. De 4 a 12 anos.",
        h1="Conte a seu filho a <em>verdadeira</em> Páscoa",
        lead="Um livro bíblico de colorir com 6 lições que contam toda a história da Páscoa. Cada lição tem a história, uma cena e um desenho para pintar, atividades e uma oração.",
        chips=["4 a 12 anos", "6 lições", "12 desenhos", "Imprime em casa"],
        pain_h="Uma Páscoa com Jesus no centro, em casa",
        pain="No meio de ovos e coelhos, é fácil a história mais importante passar batido. Com este livro, cada dia da semana da Páscoa vira uma conversa curta, um desenho para pintar e uma oração da criança.",
        steps=[("lpa-s1.jpg", "1. A história bíblica", "Uma história curta, um versículo para memorizar e a grande ideia da lição."),
               ("lpa-s2.jpg", "2. Pinte a cena", "Uma cena da história para colorir, com a turma Kingdom Kids escondida."),
               ("lpa-s3.jpg", "3. Pinte o desenho", "Um segundo desenho com a frase da lição em letras para pintar."),
               ("lpa-s4.jpg", "4. Ore e brinque", "Cobrir a palavra, completar o versículo e escrever uma oração.")],
        gallery=[f"lpa-g{i}.jpg" for i in range(1, 9)], gal_h="Alguns dos 12 desenhos",
        lessons=[("Por que existe a Páscoa?", "Adão e Eva e a promessa de Deus"), ("A primeira Páscoa", "O sangue na porta"),
                 ("O Cordeiro de Deus", "Jesus é o Cordeiro"), ("Jesus celebra a Páscoa", "A última ceia"),
                 ("Ele ressuscitou!", "O túmulo vazio"), ("Ele voltará!", "A promessa de Jesus")],
        extra=["Capa e página “Este livro é de…” para a criança escrever o nome", "6 cenas + 6 desenhos para colorir", "6 páginas de atividades e oração"],
        sample="kingdom-kids-serie-pascoa-licao-1-gratis.pdf", sample_lesson="Lição 1 da série A Verdadeira Páscoa",
        related=("../serie-pascoa/", "Para o ministério infantil: série A Verdadeira Páscoa", "R$ 19,90"),
    ),
    "pascoa-paginas-de-colorir": dict(
        key="ppa", kind="avulso", price="7,90", cover="vendas/ppa-cover.jpg",
        title="Páscoa · Páginas de colorir e atividades bíblicas para crianças",
        desc="12 páginas de Páscoa para colorir e brincar, para crianças de 4 a 9 anos. 6 histórias, do Éden ao túmulo vazio. PDF para imprimir.",
        h1="12 páginas de <em>Páscoa</em> para colorir e brincar",
        lead="Seis histórias da Páscoa em páginas para colorir e atividades: uma versão para 4 a 6 anos e outra para 7 a 9 anos. Para usar no ministério infantil ou em casa.",
        chips=["4 a 9 anos", "12 páginas", "6 histórias", "Imprime em casa"],
        pain_h="Pronto para a semana da Páscoa",
        pain="Um material curto para quando você precisa de uma atividade boa e bíblica: no domingo de Páscoa, na Escola Bíblica ou em casa com os filhos.",
        steps=[("ppa-s1.jpg", "4 a 6 anos", "Desenho grande para colorir, cobrir a palavra, versículo curto e oração."),
               ("ppa-s2.jpg", "7 a 9 anos", "Cena para colorir, exercícios, palavras embaralhadas, versículo e desenho.")],
        gallery=[f"ppa-g{i}.jpg" for i in range(1, 9)], gal_h="Algumas das 12 páginas",
        lessons=[("Por que existe a Páscoa?", ""), ("A primeira Páscoa", ""), ("O Cordeiro de Deus", ""),
                 ("Jesus celebra a Páscoa", ""), ("Ele ressuscitou!", ""), ("Ele voltará!", "")],
        extra=["6 páginas para 4 a 6 anos", "6 páginas para 7 a 9 anos"],
        sample="kingdom-kids-serie-pascoa-licao-1-gratis.pdf", sample_lesson="Lição 1 da série A Verdadeira Páscoa",
        related=("../pascoa/", "Livro de colorir A Verdadeira Páscoa", "R$ 12,90"),
    ),
    "licao-ele-ressuscitou": dict(
        key="lic", kind="avulso", price="7,90", cover="vendas/lic-cover.jpg",
        title="Ele Ressuscitou! · Lição de Páscoa para o ministério infantil",
        desc="Uma lição de Páscoa completa e pronta para ministrar, para crianças de 4 a 12 anos: guia, atividades por idade e devocional em família. PDF para imprimir.",
        h1="Uma lição pronta para o <em>domingo de Páscoa</em>",
        lead="Ele ressuscitou! (Lucas 24). A lição 5 da série A Verdadeira Páscoa, sozinha: guia de quem ministra, atividades para três faixas etárias e devocional em família.",
        chips=["4 a 12 anos", "1 lição", "9 páginas", "45 a 50 minutos"],
        pain_h="Para quando você precisa de uma lição só",
        pain="Se o seu ministério já tem um planejamento e você só precisa do domingo de Páscoa, esta lição resolve: é só imprimir e ministrar.",
        steps=[("lic-s1.jpg", "Capa da lição", "O tema, o versículo e o que vem na lição."),
               ("lic-s2.jpg", "Guia de quem ministra", "Objetivo, versículos, abertura, músicas, história, convite e oração."),
               ("lic-s3.jpg", "Atividades por idade", "Páginas para 4 a 6, 7 a 9 e 10 a 12 anos."),
               ("lic-s4.jpg", "Devocional em família", "Para as famílias continuarem em casa durante a semana.")],
        gallery=[], gal_h="",
        lessons=None,
        extra=["Capa da lição", "Guia de 2 páginas para quem ministra", "Atividades para 4–6, 7–9 e 10–12 anos", "Devocional em família com quadro de 7 dias", "Página Como usar, com roteiro de 45 a 50 minutos"],
        sample=None, sample_lesson=None,
        related=("../serie-pascoa/", "A série completa com as 6 lições de Páscoa", "R$ 19,90"),
    ),
    "pai-nosso-paginas-de-colorir": dict(
        key="ppn", kind="avulso", price="7,90", cover="vendas/ppn-cover.jpg",
        title="O Pai Nosso · Páginas de colorir e atividades bíblicas para crianças",
        desc="20 páginas do Pai Nosso para colorir e brincar, para crianças de 4 a 9 anos, uma frase da oração de cada vez. PDF para imprimir.",
        h1="O <em>Pai Nosso</em> em 20 páginas para colorir",
        lead="Uma frase da oração que Jesus ensinou em cada página, do “Pai nosso” ao “Amém”: uma versão para 4 a 6 anos e outra para 7 a 9 anos. Para usar no ministério infantil ou em casa.",
        chips=["4 a 9 anos", "20 páginas", "10 frases da oração", "Imprime em casa"],
        pain_h="Para as crianças aprenderem a orar",
        pain="Um material curto para quando você quer ensinar a oração que Jesus ensinou sem preparar uma aula inteira: na Escola Bíblica, no culto infantil ou em casa com os filhos.",
        steps=[("ppn-s1.jpg", "4 a 6 anos", "Desenho grande para colorir, cobrir a palavra, versículo curto e oração."),
               ("ppn-s2.jpg", "7 a 9 anos", "Cena para colorir, exercícios, versículo para completar e a própria oração.")],
        gallery=[f"ppn-g{i}.jpg" for i in range(1, 9)], gal_h="Algumas das 20 páginas",
        lessons=[("Deus é o meu Aba!", ""), ("O nome de Deus é santo!", ""), ("Jesus é Rei!", ""), ("Eu posso obedecer!", ""),
                 ("Deus me dá o pão!", ""), ("Eu te perdoo!", ""), ("Fuja do anzol!", ""), ("Eu te louvo, Deus!", ""),
                 ("Amém!", ""), ("Vamos orar!", "")],
        extra=["10 páginas para 4 a 6 anos", "10 páginas para 7 a 9 anos"],
        sample="kingdom-kids-serie-pai-nosso-licao-1-gratis.pdf", sample_lesson="Lição 1 da série O Pai Nosso",
        related=("../pai-nosso/", "Livro de colorir O Pai Nosso", "R$ 14,90"),
    ),
    "licao-perdoa-nos": dict(
        key="lpn", kind="avulso", price="7,90", cover="vendas/lpn-cover.jpg",
        title="Perdoa-nos · Lição sobre o perdão para o ministério infantil",
        desc="Uma lição completa e pronta para ministrar sobre o perdão (Mateus 6:12), para crianças de 4 a 12 anos: guia, atividades por idade e devocional em família. PDF para imprimir.",
        h1="Uma lição pronta sobre o <em>perdão</em>",
        lead="“Perdoa-nos as nossas dívidas, assim como nós temos perdoado aos nossos devedores” (Mateus 6:12). A lição 6 da série O Pai Nosso, sozinha: guia de quem ministra, atividades para três faixas etárias e devocional em família.",
        chips=["4 a 12 anos", "1 lição", "9 páginas", "45 a 50 minutos"],
        pain_h="Para quando você precisa de uma lição só",
        pain="As crianças vão entender que Deus nos perdoa por meio de Jesus e nos pede para perdoar os outros, mesmo quando é difícil. É só imprimir e ministrar.",
        steps=[("lpn-s1.jpg", "Capa da lição", "O tema, o versículo e o que vem na lição."),
               ("lpn-s2.jpg", "Guia de quem ministra", "Objetivo, versículos, abertura, músicas, história, convite e oração."),
               ("lpn-s3.jpg", "Atividades por idade", "Páginas para 4 a 6, 7 a 9 e 10 a 12 anos."),
               ("lpn-s4.jpg", "Devocional em família", "Para as famílias continuarem em casa durante a semana.")],
        gallery=[], gal_h="",
        lessons=None,
        extra=["Capa da lição", "Guia de 2 páginas para quem ministra", "Atividades para 4–6, 7–9 e 10–12 anos", "Devocional em família com quadro de 7 dias", "Página Como usar, com roteiro de 45 a 50 minutos"],
        sample=None, sample_lesson=None,
        related=("../serie-pai-nosso/", "A série completa com as 10 lições do Pai Nosso", "R$ 19,90"),
    ),
    "familia-paginas-de-colorir": dict(
        key="pfa", kind="avulso", price="7,90", cover="vendas/pfa-cover.jpg",
        title="Família, Presente de Deus · Páginas de colorir e atividades bíblicas para crianças",
        desc="12 páginas sobre o plano de Deus para a família para colorir e brincar, para crianças de 4 a 9 anos. 6 histórias bíblicas. PDF para imprimir.",
        h1="A <em>família</em> é ideia de Deus: 12 páginas para colorir",
        lead="Seis histórias bíblicas sobre a família em páginas para colorir e atividades: uma versão para 4 a 6 anos e outra para 7 a 9 anos. Para usar no ministério infantil ou em casa.",
        chips=["4 a 9 anos", "12 páginas", "6 histórias", "Imprime em casa"],
        pain_h="Um tema que toca a casa de cada criança",
        pain="Um material curto para falar de família com as crianças: no Dia das Mães, no Dia dos Pais, na Escola Bíblica ou em casa.",
        steps=[("pfa-s1.jpg", "4 a 6 anos", "Desenho grande para colorir, cobrir a palavra, versículo curto e oração."),
               ("pfa-s2.jpg", "7 a 9 anos", "Cena para colorir, exercícios, versículo para completar e desenho.")],
        gallery=[f"pfa-g{i}.jpg" for i in range(1, 9)], gal_h="Algumas das 12 páginas",
        lessons=[("Deus fez a família!", ""), ("Somos um time!", ""), ("Jesus está na minha casa!", ""),
                 ("Deus cuida de nós!", ""), ("Eu posso ajudar em casa!", ""), ("Sou da família de Deus!", "")],
        extra=["6 páginas para 4 a 6 anos", "6 páginas para 7 a 9 anos"],
        sample="kingdom-kids-serie-familia-licao-1-gratis.pdf", sample_lesson="Lição 1 da série Família, Presente de Deus",
        related=("../familia/", "Livro de colorir Família, Presente de Deus", "R$ 12,90"),
    ),
    "licao-o-time-familia": dict(
        key="lfa", kind="avulso", price="7,90", cover="vendas/lfa-cover.jpg",
        title="O Time Família · Lição sobre a família para o ministério infantil",
        desc="Uma lição completa e pronta para ministrar sobre o papel de cada um na família e a obediência (João 14:15), para crianças de 4 a 12 anos. PDF para imprimir.",
        h1="Uma lição pronta sobre o <em>time família</em>",
        lead="“Se me amardes, guardareis os meus mandamentos” (João 14:15). A lição 2 da série Família, Presente de Deus, sozinha: guia de quem ministra, atividades para três faixas etárias e devocional em família.",
        chips=["4 a 12 anos", "1 lição", "9 páginas", "45 a 50 minutos"],
        pain_h="Para quando você precisa de uma lição só",
        pain="As crianças vão entender o valor do papel de cada um na família, pai, mãe, irmãos e filhos, e que obedecer é uma forma de amar. É só imprimir e ministrar.",
        steps=[("lfa-s1.jpg", "Capa da lição", "O tema, o versículo e o que vem na lição."),
               ("lfa-s2.jpg", "Guia de quem ministra", "Objetivo, versículos, abertura, músicas, história, convite e oração."),
               ("lfa-s3.jpg", "Atividades por idade", "Páginas para 4 a 6, 7 a 9 e 10 a 12 anos."),
               ("lfa-s4.jpg", "Devocional em família", "Para as famílias continuarem em casa durante a semana.")],
        gallery=[], gal_h="",
        lessons=None,
        extra=["Capa da lição", "Guia de 2 páginas para quem ministra", "Atividades para 4–6, 7–9 e 10–12 anos", "Devocional em família com quadro de 7 dias", "Páginas Como usar e Termos de uso"],
        sample=None, sample_lesson=None,
        related=("../serie-familia/", "A série completa com as 6 lições sobre a família", "R$ 19,90"),
    ),
}

FAQ = {
    "serie": [
        ("É um material impresso?", "Não. É um arquivo PDF para imprimir. Você recebe o acesso por e-mail logo depois da compra e imprime na igreja, em casa ou numa gráfica."),
        ("Posso imprimir para o ministério todo?", "Pode. Imprima quantas cópias precisar para a sua família e para a sua igreja local. Só não pode revender nem distribuir o arquivo."),
        ("Para que idade é?", "De 4 a 12 anos. Cada lição tem uma página de atividade para 4 a 6 anos, outra para 7 a 9 e outra para 10 a 12."),
        ("Quanto tempo dura cada lição?", "O roteiro sugerido é de 45 a 50 minutos, mas o guia mostra o que encurtar se você tiver menos tempo."),
        ("Como recebo?", "A Hotmart envia o acesso para o seu e-mail. O PDF fica na área de membros, e você pode baixar quando quiser."),
        ("E se eu não gostar?", "Você tem 7 dias de garantia. Se não gostar, pede o reembolso pela própria Hotmart."),
    ],
    "livro": [
        ("É um livro impresso?", "Não. É um arquivo PDF em tamanho A4. Você recebe o acesso por e-mail logo depois da compra e imprime em casa ou numa gráfica."),
        ("Posso imprimir mais de uma vez?", "Pode. Imprima quantas vezes quiser para os seus filhos e para a sua família. Só não pode revender nem distribuir o arquivo."),
        ("Para que idade é?", "De 4 a 12 anos. Os menores pintam e fazem as atividades com ajuda; os maiores leem sozinhos e escrevem a própria oração."),
        ("Como recebo?", "A Hotmart envia o acesso para o seu e-mail. O PDF fica na área de membros, e você pode baixar quando quiser."),
        ("E se eu não gostar?", "Você tem 7 dias de garantia. Se não gostar, pede o reembolso pela própria Hotmart."),
    ],
}
FAQ["avulso"] = FAQ["serie"]

WHO = {
    "serie": "Feijão e Suzana Costa são pastores do ministério infantil em São Paulo. As séries nasceram das ministrações que eles fazem com as crianças na igreja e foram pensadas para qualquer tio ou tia que ministra, com ou sem experiência.",
    "livro": "Feijão e Suzana Costa são pastores do ministério infantil em São Paulo. Os livros nasceram das ministrações que eles fazem com as crianças na igreja e foram pensados para os pais continuarem a conversa em casa.",
}
WHO["avulso"] = WHO["serie"]


def lessons_html(p):
    out = ""
    if p["lessons"]:
        lis = "".join(f"<li><b>{e(t)}</b>{f'<span>{e(s)}</span>' if s else ''}</li>" for t, s in p["lessons"])
        out += f'<ol class="lessons">{lis}</ol>'
    extra = p.get("extra") or SER_EXTRA
    out += '<ul class="checks">' + "".join(f"<li>{e(x)}</li>" for x in extra) + "</ul>"
    return out


def foot(pay_note=True):
    return f'''<footer><div class="wrap">
  <p><b>Garantia de 7 dias</b> pela Hotmart · Pagamento por Pix, cartão ou boleto</p>
  <p>Siga <a href="{IG}" target="_blank" rel="noopener">@feijaocosta</a> no Instagram · <a href="../">Conheça todos os materiais da Kingdom Kids</a><br />© 2026 Kingdom Kids · <a href="https://kingdomapps.net/">Kingdom Apps</a> · <a href="https://kingdomapps.net/privacidade/" data-ka-cookies>Cookies</a></p>
</div></footer>'''


def page(slug, p):
    k, kind = p["key"], p["kind"]
    pay = PAY[k]
    url = f"{BASE}pt/{slug}/"
    sec = ("Para famílias", f"{BASE}pt/#familias") if kind == "livro" else ("Para o ministério infantil", f"{BASE}pt/#ministerio")
    LD = product_ld(url, p["title"], p["desc"], f"{BASE}img/vendas/{k}-hero.jpg", p["price"], pay,
                    [("Kingdom Kids", f"{BASE}pt/"), sec, (p["title"].split(" · ")[0], url)])
    steps_src = p.get("steps") or SER_STEPS(k)
    steps = "".join(f'<figure class="pg"><img src="../../img/vendas/{img}" alt="{e(h)}" loading="lazy" width="760" height="1075" /><figcaption><b>{e(h)}</b>{e(t)}</figcaption></figure>' for img, h, t in steps_src)
    gal_list = p.get("gallery", [f"{k}-g{i}.jpg" for i in range(1, 9)])
    gal_h = p.get("gal_h", "Algumas páginas da série")
    gal = "".join(f'<img src="../../img/vendas/{g}" alt="Página do material" loading="lazy" width="420" height="594" />' for g in gal_list)
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in p["chips"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ[kind])
    noun = {"serie": "a série", "livro": "o livro", "avulso": "o material"}[kind]
    buy = f'<a class="btn g big" href="{pay}">Quero {noun} · R$ {p["price"]}</a>'
    sample = ""
    if p.get("sample"):
        sample = f'''<section class="block alt"><div class="wrap narrow" style="text-align:center">
  <h2>Comece com a Lição 1 grátis</h2>
  <p class="sub">Receba a {e(p["sample_lesson"])}, com o guia de quem ministra, as atividades e o devocional, e veja como é por dentro antes de comprar.</p>
  <div class="btns center"><a class="btn y big" href="../amostra-gratis/{SAMPLE_PAGE[p["sample"]]}/">Quero a Lição 1 grátis</a></div>
</div></section>'''
    related = ""
    if p.get("related"):
        href, label, price = p["related"]
        related = f'<p style="text-align:center;margin-top:14px">{e(label)} · {price} · <a href="{href}">ver</a></p>'
    gal_sec = ""
    if gal_list:
        gal_sec = f'''<section class="block alt"><div class="wrap">
  <h2>{e(gal_h)}</h2>
  <p class="sub">Páginas reais do material, para imprimir em preto e branco ou em cores.</p>
  <div class="gallery">{gal}</div>
</div></section>'''
    how3 = "Imprima quantas cópias precisar para a sua família e a sua igreja local." if kind != "livro" else "Imprima em A4 quantas vezes quiser para os seus filhos. Uma lição por dia ou por semana."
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
<meta property="og:image" content="{BASE}img/vendas/{k}-hero.jpg" />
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
  <a class="btn g navbuy" href="{pay}">Comprar · R$ {p["price"]}</a>
</div></header>

<section class="hero"><div class="wrap">
  <div>
    <h1 class="display">{p["h1"]}</h1>
    <p class="lead">{e(p["lead"])}</p>
    <div class="pricebox"><div><span class="pr">R$ {p["price"]}</span><span class="pm">PDF para imprimir · acesso imediato</span></div>{buy}</div>
    <div class="chips">{chips}</div>
  </div>
  <div class="cover"><img src="../../img/{p["cover"]}" alt="{e(p["title"])}" width="600" height="600" /></div>
</div></section>

<section class="block alt"><div class="wrap narrow">
  <h2>{e(p["pain_h"])}</h2>
  <p class="sub">{e(p["pain"])}</p>
  <img class="mock" src="../../img/vendas/{k}-hero.jpg" alt="Páginas do material" width="1200" height="900" loading="lazy" />
</div></section>

<section class="block"><div class="wrap">
  <h2>Veja como é por dentro</h2>
  <p class="sub">Páginas reais do material.</p>
  <div class="pages n{len(steps_src)}">{steps}</div>
</div></section>
{gal_sec}
<section class="block"><div class="wrap narrow">
  <h2>O que vem</h2>
  {lessons_html(p)}
  <div class="btns center">{buy}</div>
  {related}
</div></section>
{sample}
<section class="block{'' if sample else ' alt'}" id="how"><div class="wrap">
  <h2>Como funciona</h2>
  <div class="steps" style="margin-top:20px">
    <div class="step"><h3>Compre pela Hotmart</h3><p>Pagamento por Pix, cartão ou boleto, em ambiente seguro.</p></div>
    <div class="step"><h3>Receba por e-mail</h3><p>O acesso chega na hora. Baixe o PDF no celular ou no computador.</p></div>
    <div class="step"><h3>Imprima e use</h3><p>{how3}</p></div>
  </div>
</div></section>

<section class="block alt"><div class="wrap about">
  <img src="../../img/praying.jpg" alt="Criança orando" loading="lazy" />
  <div><h2>Quem fez</h2><p class="sub" style="margin:0">{e(WHO[kind])}</p></div>
</div></section>

<section class="block"><div class="wrap narrow">
  <h2>Perguntas frequentes</h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="block final"><div class="wrap narrow">
  <h2>Comece hoje</h2>
  <p class="sub">R$ {p["price"]} · PDF para imprimir · garantia de 7 dias</p>
  <div class="btns center">{buy}</div>
</div></section>

{foot()}
<div class="stickybuy"><span>R$ {p["price"]}</span><a class="btn g" href="{pay}">Comprar</a></div>
<script>
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
if(a.host!==location.host){{try{{gtag('event','click_store',{{store:'br_checkout',link_url:a.href,page_lang:'pt',page:'vendas-{slug}'}});}}catch(err){{}}}}
else if(a.pathname.indexOf('/amostra-gratis/')>-1){{try{{gtag('event','sample_click',{{sample:'{slug}'}});}}catch(err){{}}}}}},true);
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
    print("ok", len(PRODUCTS))
