#!/usr/bin/env python3
"""Builds the bilingual BMPC static site into public/. Run: python3 tools/build.py"""
import os, shutil, html

SITE = {"en": "Bab-el-Mandeb Policy Centre", "fr": "Centre de politiques de Bab-el-Mandeb"}
CONTACT_EMAIL = "djamauk@gmail.com"   # replace with a domain address at launch
CONTACT_PHONE = "+253 364899"
CONTACT_ADDRESS = "Barwaqo 2, Phase 2, Balbala, Djibouti"
NOINDEX = True          # set False at launch (also edit public/robots.txt rule)
BASE_URL = ""           # set at launch, e.g. "https://babelmandebpolicycentre.org"

PAGES = ["index", "about", "research", "independence", "publications", "contact"]
NAV = {
 "en": {"index": "Home", "about": "About", "research": "Research", "independence": "Independence", "publications": "Publications", "contact": "Contact"},
 "fr": {"index": "Accueil", "about": "À propos", "research": "Recherche", "independence": "Indépendance", "publications": "Publications", "contact": "Contact"},
}

AREAS = {
 "en": [
  ("Ports, trade and logistics", "How Djibouti's ports, corridors and logistics services can raise national income, create jobs and stay competitive in a crowded region."),
  ("Education, language and skills", "What Djibouti's schools, universities and training systems deliver, how language of instruction shapes learning, and which skills the economy needs."),
  ("Water, energy and climate", "Water security, affordable and clean energy, and adaptation to heat and drought in one of the driest countries in the world."),
 ],
 "fr": [
  ("Ports, commerce et logistique", "Comment les ports, corridors et services logistiques de Djibouti peuvent accroître le revenu national, créer des emplois et rester compétitifs dans une région très concurrentielle."),
  ("Éducation, langues et compétences", "Ce que produisent les écoles, universités et systèmes de formation de Djibouti, comment la langue d'enseignement influence l'apprentissage, et quelles compétences l'économie requiert."),
  ("Eau, énergie et climat", "Sécurité de l'eau, énergie propre et abordable, adaptation à la chaleur et à la sécheresse dans l'un des pays les plus arides du monde."),
 ],
}

T = {
"en": {
 "tag": "Independent research for Djibouti's future.",
 "lede": "Bab-el-Mandeb Policy Centre is an independent, non-partisan think tank being established in Djibouti. We produce evidence-based research on the questions that shape the country's economy, society and environment, and we publish it openly online.",
 "status": "The Centre is being established under Djiboutian law. This site is a preview and will be updated at launch.",
 "areas_h": "Research areas", "areas_p": "Our first programme covers three areas.",
 "how_h": "How we work",
 "how": [("Evidence first", "Every publication states its data, method and limits."),
         ("Open access", "Reports are free to read, download and cite."),
         ("Independent", "No funder can change a conclusion or delay a publication."),
         ("Bilingual", "We publish in French and English.")],
 "about_h": "About the Centre",
 "about": ["The Bab-el-Mandeb strait is one of the world's busiest sea lanes, and it sits at Djibouti's door. The name reflects our location and our outlook: a small country at a crossing point, whose decisions matter far beyond its size.",
           "The Centre is an association governed by Djiboutian law, founded to give policymakers, businesses, civil society and citizens rigorous and accessible research on Djibouti's priorities.",
           "We do not belong to any party, government or company. We do not lobby, and we do not accept funding that comes with conditions on our findings."],
 "mission_h": "Mission", "mission": "To improve public decisions in Djibouti through independent, evidence-based research that anyone can read.",
 "research_h": "Research programme", "research_p": "Phase one focuses on three areas. Further areas will be added as capacity grows.",
 "ind_h": "Independence and funding",
 "ind": ["No funder can change a conclusion or delay a publication.",
         "No single funder may provide more than 40 percent of annual income.",
         "We publish our funders every year.",
         "Foreign grants are accepted only with the approval required by Djiboutian authorities.",
         "Researchers declare their interests, and external experts review our reports before release."],
 "pub_h": "Publications", "pub_p": "Our first publications will appear here. Reports, policy briefs and data will be free to read and download, in French and English.",
 "pub_soon": "No publications yet. The first programme of work is being scoped.",
 "contact_h": "Contact", "contact_p": "We welcome researchers, institutions and funders who share our commitment to independent research.",
 "contact_none": "Contact details will be published at launch.",
 "call_h": "Contribute", "call_p": "We are looking for researchers, reviewers and partners in Djibouti and abroad who can help build the Centre.",
 "foot": "An independent think tank being established in Djibouti.",
 "privacy": "This site does not use cookies or tracking.",
 "lang": "Français", "read": "Read more",
},
"fr": {
 "tag": "Une recherche indépendante pour l'avenir de Djibouti.",
 "lede": "Le Centre de politiques de Bab-el-Mandeb est un groupe de réflexion indépendant et non partisan en cours de création à Djibouti. Nous produisons des recherches fondées sur les faits sur les questions qui façonnent l'économie, la société et l'environnement du pays, et nous les publions librement en ligne.",
 "status": "Le Centre est en cours de constitution selon le droit djiboutien. Ce site est un aperçu et sera mis à jour au lancement.",
 "areas_h": "Domaines de recherche", "areas_p": "Notre premier programme couvre trois domaines.",
 "how_h": "Notre méthode",
 "how": [("Les faits d'abord", "Chaque publication indique ses données, sa méthode et ses limites."),
         ("Libre accès", "Les rapports sont gratuits à lire, télécharger et citer."),
         ("Indépendance", "Aucun financeur ne peut modifier une conclusion ni retarder une publication."),
         ("Bilingue", "Nous publions en français et en anglais.")],
 "about_h": "À propos du Centre",
 "about": ["Le détroit de Bab-el-Mandeb est l'une des routes maritimes les plus fréquentées du monde, et il se trouve aux portes de Djibouti. Notre nom reflète notre position et notre regard : un petit pays à un carrefour, dont les décisions comptent bien au-delà de sa taille.",
           "Le Centre est une association régie par le droit djiboutien, fondée pour offrir aux décideurs, aux entreprises, à la société civile et aux citoyens des recherches rigoureuses et accessibles sur les priorités de Djibouti.",
           "Nous n'appartenons à aucun parti, gouvernement ou entreprise. Nous ne faisons pas de lobbying et n'acceptons aucun financement assorti de conditions sur nos conclusions."],
 "mission_h": "Mission", "mission": "Améliorer les décisions publiques à Djibouti grâce à une recherche indépendante, fondée sur les faits, que chacun peut lire.",
 "research_h": "Programme de recherche", "research_p": "La première phase se concentre sur trois domaines. D'autres seront ajoutés à mesure que nos capacités grandiront.",
 "ind_h": "Indépendance et financement",
 "ind": ["Aucun financeur ne peut modifier une conclusion ni retarder une publication.",
         "Aucun financeur ne peut fournir plus de 40 % des revenus annuels.",
         "Nous publions chaque année la liste de nos financeurs.",
         "Les dons étrangers ne sont acceptés qu'avec l'autorisation requise par les autorités djiboutiennes.",
         "Les chercheurs déclarent leurs intérêts et des experts externes relisent nos rapports avant publication."],
 "pub_h": "Publications", "pub_p": "Nos premières publications apparaîtront ici. Rapports, notes de politique et données seront en accès libre, en français et en anglais.",
 "pub_soon": "Aucune publication pour le moment. Le premier programme de travail est en cours de définition.",
 "contact_h": "Contact", "contact_p": "Nous accueillons les chercheurs, institutions et financeurs qui partagent notre engagement pour une recherche indépendante.",
 "contact_none": "Les coordonnées seront publiées au lancement.",
 "call_h": "Contribuer", "call_p": "Nous recherchons des chercheurs, des relecteurs et des partenaires à Djibouti et à l'étranger pour aider à bâtir le Centre.",
 "foot": "Un groupe de réflexion indépendant en cours de création à Djibouti.",
 "privacy": "Ce site n'utilise ni cookies ni outils de suivi.",
 "lang": "English", "read": "En savoir plus",
}}

LOGO = '''<svg viewBox="0 0 48 48" width="40" height="40" aria-hidden="true"><rect width="48" height="48" rx="8" fill="#0f2a43"/><path d="M8 17c6 4 10-4 16 0s10-4 16 0" fill="none" stroke="#e8c27a" stroke-width="3" stroke-linecap="round"/><path d="M8 27c6 4 10-4 16 0s10-4 16 0" fill="none" stroke="#7fc4c0" stroke-width="3" stroke-linecap="round"/><path d="M8 37c6 4 10-4 16 0s10-4 16 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".55"/></svg>'''

CSS = """
:root{--navy:#0f2a43;--sand:#f6f1e7;--gold:#b8832a;--teal:#1f7a78;--ink:#1d2733;--mute:#5b6773;--line:#e2dccd}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:18px/1.65 Georgia,'Times New Roman',serif;color:var(--ink);background:#fff}
h1,h2,h3,nav,.btn,.tag,footer,.status{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
a{color:var(--teal)}a:hover{color:var(--navy)}
.wrap{max-width:1040px;margin:0 auto;padding:0 22px}
header{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--navy);font:700 16px/1.2 system-ui,sans-serif}
.brand small{display:block;font-weight:500;color:var(--mute);font-size:12px;letter-spacing:.04em}
nav{display:flex;gap:18px;flex-wrap:wrap;align-items:center;font-size:15px}
nav a{text-decoration:none;color:var(--ink);padding:4px 0;border-bottom:2px solid transparent}
nav a[aria-current=page],nav a:hover{border-color:var(--gold)}
nav a.lang{border:1px solid var(--navy);border-radius:6px;padding:3px 10px;color:var(--navy)}
.status{background:var(--sand);border-bottom:1px solid var(--line);font-size:14px;color:var(--mute);padding:8px 0}
.hero{background:var(--navy);color:#fff;padding:84px 0 76px}
.hero h1{font-size:clamp(34px,5.4vw,56px);line-height:1.1;margin:0 0 20px;max-width:760px;letter-spacing:-.01em}
.hero p{max-width:700px;font-size:20px;color:#d7e0e8;margin:0}
.hero .tag{display:inline-block;color:var(--gold);letter-spacing:.14em;text-transform:uppercase;font-size:13px;margin-bottom:18px;color:#e8c27a}
section{padding:60px 0}section.alt{background:var(--sand)}
h2{font-size:30px;line-height:1.2;color:var(--navy);margin:0 0 14px}
h3{font-size:19px;color:var(--navy);margin:0 0 8px}
.grid{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin-top:26px}
.card{border:1px solid var(--line);border-top:4px solid var(--gold);background:#fff;padding:22px;border-radius:6px}
.card p{margin:0;font-size:16px;color:var(--mute)}
.card.t{border-top-color:var(--teal)}
ul.clean{padding-left:20px}ul.clean li{margin:8px 0}
.page-title{background:var(--sand);padding:50px 0 34px;border-bottom:1px solid var(--line)}
.page-title h1{margin:0;font-size:38px;color:var(--navy)}
.prose{max-width:720px}
.btn{display:inline-block;background:var(--gold);color:#fff;text-decoration:none;padding:11px 20px;border-radius:6px;font-weight:600;font-size:15px;margin-top:18px}
.btn:hover{background:var(--navy);color:#fff}
footer{background:var(--navy);color:#c9d4de;padding:38px 0;font-size:14px}
footer a{color:#e8c27a}
footer .wrap{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
@media(max-width:640px){body{font-size:17px}.hero{padding:56px 0}nav{gap:12px;font-size:14px}}
"""

def esc(s): return html.escape(s, quote=True)

def path(lang, page):
    base = "/" if lang == "en" else "/fr/"
    return base if page == "index" else f"{base}{page}/"

def layout(lang, page, title, body, desc):
    t = T[lang]; other = "fr" if lang == "en" else "en"
    nav = "".join(f'<a href="{path(lang,p)}"{" aria-current=page" if p==page else ""}>{NAV[lang][p]}</a>' for p in PAGES)
    robots = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ""
    alt = f'<link rel="alternate" hreflang="{other}" href="{BASE_URL}{path(other,page)}">\n<link rel="alternate" hreflang="{lang}" href="{BASE_URL}{path(lang,page)}">\n'
    full = SITE[lang] if page == "index" else f"{title} · {SITE[lang]}"
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{alt}<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<style>{CSS}</style></head><body>
<header><div class="wrap"><a class="brand" href="{path(lang,'index')}">{LOGO}<span>{esc(SITE[lang])}<small>BMPC</small></span></a>
<nav aria-label="Main">{nav}<a class="lang" href="{path(other,page)}" hreflang="{other}" lang="{other}">{t['lang']}</a></nav></div></header>
<div class="status"><div class="wrap">{esc(t['status'])}</div></div>
{body}
<footer><div class="wrap"><div><strong>{esc(SITE[lang])}</strong><br>{esc(t['foot'])}</div><div>{esc(CONTACT_ADDRESS)}<br><a href="mailto:{esc(CONTACT_EMAIL)}">{esc(CONTACT_EMAIL)}</a> · {esc(CONTACT_PHONE)}<br>{esc(t['privacy'])} © 2026 BMPC</div></div></footer>
</body></html>'''

def title_block(h): return f'<div class="page-title"><div class="wrap"><h1>{esc(h)}</h1></div></div>'

def area_cards(lang, cls=("", "t", "")):
    return '<div class="grid">' + "".join(f'<div class="card {cls[i]}"><h3>{esc(n)}</h3><p>{esc(d)}</p></div>' for i,(n,d) in enumerate(AREAS[lang])) + '</div>'

def build_page(lang, page):
    t = T[lang]
    if page == "index":
        how = '<div class="grid">' + "".join(f'<div class="card t"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a,b in t["how"]) + '</div>'
        body = f'''<div class="hero"><div class="wrap"><span class="tag">BMPC · Djibouti</span><h1>{esc(t['tag'])}</h1><p>{esc(t['lede'])}</p><a class="btn" href="{path(lang,'research')}">{esc(t['areas_h'])}</a></div></div>
<section><div class="wrap"><h2>{esc(t['areas_h'])}</h2><p>{esc(t['areas_p'])}</p>{area_cards(lang)}</div></section>
<section class="alt"><div class="wrap"><h2>{esc(t['how_h'])}</h2>{how}</div></section>'''
        return layout(lang, page, "", body, t["lede"])
    if page == "about":
        ps = "".join(f"<p>{esc(x)}</p>" for x in t["about"])
        body = title_block(t["about_h"]) + f'<section><div class="wrap prose">{ps}<h2>{esc(t["mission_h"])}</h2><p>{esc(t["mission"])}</p></div></section>'
        return layout(lang, page, t["about_h"], body, t["about"][1])
    if page == "research":
        body = title_block(t["research_h"]) + f'<section><div class="wrap"><p class="prose">{esc(t["research_p"])}</p>{area_cards(lang)}</div></section>'
        return layout(lang, page, t["research_h"], body, t["research_p"])
    if page == "independence":
        li = "".join(f"<li>{esc(x)}</li>" for x in t["ind"])
        body = title_block(t["ind_h"]) + f'<section><div class="wrap prose"><ul class="clean">{li}</ul></div></section>'
        return layout(lang, page, t["ind_h"], body, t["ind"][0])
    if page == "publications":
        body = title_block(t["pub_h"]) + f'<section><div class="wrap prose"><p>{esc(t["pub_p"])}</p><div class="card"><p>{esc(t["pub_soon"])}</p></div></div></section>'
        return layout(lang, page, t["pub_h"], body, t["pub_p"])
    if page == "contact":
        c = (f'<a href="mailto:{esc(CONTACT_EMAIL)}">{esc(CONTACT_EMAIL)}</a><br>'
             f'<a href="tel:{CONTACT_PHONE.replace(" ","")}">{esc(CONTACT_PHONE)}</a><br>{esc(CONTACT_ADDRESS)}')
        body = title_block(t["contact_h"]) + f'<section><div class="wrap prose"><p>{esc(t["contact_p"])}</p><p><strong>{c}</strong></p><h2>{esc(t["call_h"])}</h2><p>{esc(t["call_p"])}</p></div></section>'
        return layout(lang, page, t["contact_h"], body, t["contact_p"])

def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)

def main():
    root = os.path.join(os.path.dirname(__file__), "..", "public")
    root = os.path.abspath(root)
    shutil.rmtree(root, ignore_errors=True); os.makedirs(root + "/assets")
    for lang in ("en", "fr"):
        for page in PAGES:
            rel = path(lang, page).lstrip("/")
            write(os.path.join(root, rel, "index.html"), build_page(lang, page))
    write(root + "/assets/favicon.svg", LOGO.replace(' aria-hidden="true"', '').replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' width="40" height="40"', ''))
    write(root + "/assets/logo.svg", LOGO.replace(' aria-hidden="true"', '').replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' width="40" height="40"', ' width="256" height="256"'))
    write(root + "/robots.txt", "User-agent: *\nDisallow: /\n" if NOINDEX else "User-agent: *\nAllow: /\n")
    write(root + "/404.html", layout("en", "index", "Not found", '<section><div class="wrap prose"><h2>Page not found / Page introuvable</h2><p><a href="/">Home</a> · <a href="/fr/">Accueil</a></p></div></section>', "Not found"))
    print("built", sum(len(f) for _,_,f in os.walk(root)), "files")
main()
