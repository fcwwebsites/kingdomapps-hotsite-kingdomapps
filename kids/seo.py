"""Dados estruturados (JSON-LD) das páginas de venda: Product com Offer e BreadcrumbList."""
import json

BASE = "https://kingdomapps.net/kids/"


def product_ld(url, name, desc, image, price, pay, crumbs):
    """price no formato '7,90'; crumbs = [(nome, url), ...] do início até a página."""
    data = [
        {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": name,
            "description": desc,
            "image": image,
            "url": url,
            "brand": {"@type": "Brand", "name": "Kingdom Kids"},
            "author": {"@type": "Person", "name": "Feijão Costa"},
            "inLanguage": "pt-BR",
            "offers": {
                "@type": "Offer",
                "price": price.replace(",", "."),
                "priceCurrency": "BRL",
                "availability": "https://schema.org/InStock",
                "url": pay,
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                for i, (n, u) in enumerate(crumbs)
            ],
        },
    ]
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
