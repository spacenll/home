#!/usr/bin/env python3
"""يولّد صفحات الموقع الثابتة من قالب واحد (هيدر/فوتر/SEO مشتركة).  الاستخدام: python3 tools/build_pages.py"""
import html, json, os, re, urllib.parse
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
BASE = "https://spacenll.com"
WA = "https://api.whatsapp.com/send?phone=96877267075&text=" + urllib.parse.quote("مرحباً علاء، أود الاستفسار عن خدماتك.")
e = html.escape
D = json.load(open("assets/data/works.json", encoding="utf-8"))
CATS = {c["id"]: c["label"] for c in D["categories"]}

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-palette" viewBox="0 0 24 24"><path d="M12 3c-4.97 0-9 4.03-9 9s4.03 9 9 9c.83 0 1.5-.67 1.5-1.5 0-.39-.15-.74-.39-1.01-.23-.26-.38-.61-.38-.99 0-.83.67-1.5 1.5-1.5H16c2.76 0 5-2.24 5-5 0-4.42-4.03-8-9-8zm-5.5 9c-.83 0-1.5-.67-1.5-1.5S5.67 9 6.5 9 8 9.67 8 10.5 7.33 12 6.5 12zm3-4C8.67 8 8 7.33 8 6.5S8.67 5 9.5 5s1.5.67 1.5 1.5S10.33 8 9.5 8zm5 0c-.83 0-1.5-.67-1.5-1.5S13.67 5 14.5 5s1.5.67 1.5 1.5S15.33 8 14.5 8zm3 4c-.83 0-1.5-.67-1.5-1.5S16.67 9 17.5 9s1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></symbol>
<symbol id="i-video" viewBox="0 0 24 24"><path d="M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z"/></symbol>
<symbol id="i-code" viewBox="0 0 24 24"><path d="M9.4 16.6L4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0l4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z"/></symbol>
<symbol id="i-calc" viewBox="0 0 24 24"><path fill-rule="evenodd" d="M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zm1 2v4h10V4H7zm1 6.5a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm4 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm4 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2zM8 15a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm4 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm4 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M7.41 15.41L12 10.83l4.59 4.58L18 14l-6-6-6 6z"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></symbol>
<symbol id="i-prev" viewBox="0 0 24 24"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6z"/></symbol>
<symbol id="i-next" viewBox="0 0 24 24"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M9 16.2L4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z"/></symbol>
<symbol id="i-yt" viewBox="0 0 24 24"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></symbol>
<symbol id="i-wa" viewBox="0 0 32 32"><path d="M16.04 2.01C8.34 2.01 2.01 8.34 2.01 16.04c0 2.77.72 5.47 2.09 7.85L2 30l6.28-1.65a14.02 14.02 0 0 0 7.76 2.27c7.7 0 14.04-6.34 14.04-14.04 0-7.7-6.34-14.04-14.04-14.04zm0 25.63c-2.3 0-4.55-.62-6.52-1.8l-.47-.28-3.72.98.99-3.62-.31-.48a11.6 11.6 0 1 1 10.03 5.2zm6.37-8.73c-.35-.18-2.06-1.02-2.38-1.13-.32-.12-.55-.18-.78.18-.23.35-.9 1.13-1.1 1.36-.2.23-.41.26-.76.09-.35-.18-1.48-.54-2.82-1.72-1.04-.93-1.74-2.08-1.95-2.43-.2-.35-.02-.54.15-.72.16-.16.35-.41.52-.62.18-.2.23-.35.35-.58.12-.23.06-.44-.03-.62-.09-.18-.78-1.88-1.07-2.58-.28-.67-.56-.58-.78-.59h-.66c-.23 0-.6.09-.9.44-.3.35-1.18 1.15-1.18 2.8 0 1.65 1.21 3.25 1.38 3.48.18.23 2.38 3.63 5.76 5.09.8.35 1.42.56 1.91.72.8.25 1.53.22 2.1.13.64-.1 2.06-.84 2.35-1.65.29-.8.29-1.49.2-1.65-.09-.15-.32-.23-.67-.41z"/></symbol>
<symbol id="i-omr" viewBox="0 0 212.82 129.24"><path d="M80.99,63.96c-.44-12.71,3.64-25.13,11.04-35.35,6.05-8.35,12.07-11.3,22.45-8.29,7.67,2.22,14.42,7.47,19.91,13.09l-6.92,27.14c-.37.1-.37-.15-.53-.32-2.26-2.24-4.28-4.8-6.67-6.99-6.98-6.36-19.14-13.83-28.41-7.72-8.59,5.66-.57,13.41,4.03,18.45h98.18l-10.62,18.21h-63.94c1.22.95,2.69,1.75,4.05,2.5,3.57,1.98,7.57,3.9,11.41,5.28,1.18.42,5.29,1.89,6.26,1.89h34.24l-10.72,18.21H18.76l10.72-18.21h65.74c-2.68-3.13-5.39-6.24-7.68-9.68h-50.37l10.62-18.21h33.2Z"/></symbol>
</defs></svg>'''
ico = lambda n, c="icon": f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="/#i-{n}"/></svg>'.replace('href="/#', 'href="#')

SOC = [("youtube","يوتيوب","https://www.youtube.com/user/TheTreeinformation/"),("linkedin","لينكدإن","https://www.linkedin.com/in/alaa-aldin-khalil-b52b30235/"),
       ("instagram","إنستغرام","https://www.instagram.com/spacenll/"),("twitter","إكس (تويتر)","https://x.com/spacenll"),("tiktok","تيك توك","https://www.tiktok.com/@spacenll"),
       ("facebook","فيسبوك","https://www.facebook.com/alaakhalil99"),("whatsapp","واتساب",WA),("pinterest","بينتريست","https://pin.it/7J3XF1KtV")]
SAMEAS = [u for k,_,u in SOC if k != "whatsapp"]

def header(active="", home=False):
    p = "" if home else "/"
    cur = lambda k: ' aria-current="page"' if active == k else ""
    works = '<a href="#portfolio">الأعمال</a>' if home else f'<a href="/gallery.html"{cur("gallery")}>الأعمال</a>'
    return f'''<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="/" aria-label="الصفحة الرئيسية — م. علاء الدين خليل"><img src="/assets/img/logo.png" width="32" height="39" alt=""><span>م. علاء الدين خليل</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="فتح القائمة"><i></i></button>
<nav class="nav" id="nav" aria-label="القائمة الرئيسية">
<ul class="nav-links"><li><a href="/">الرئيسية</a></li><li><a href="{p}#services">الخدمات</a></li><li>{works}</li><li><a href="/pos/"{cur("pos")}>نظام POS</a></li><li><a href="{p}#contact">تواصل معي</a></li></ul>
<a class="btn btn-gold" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} ابدأ مشروعك</a></nav></div></header>'''

def footer():
    soc = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener noreferrer" aria-label="{l}"><i class="fa-brands fa-{k}" aria-hidden="true"></i></a>' for k,l,u in SOC)
    return f'''<footer class="site-footer" id="contact"><div class="wrap">
<div class="f-top"><div class="f-brand"><strong>Eng. Ala Aldin Khalil</strong><p>نحوّل رؤيتك إلى واقع رقمي ملموس، ونبني معاً علامة استثنائية.</p><div class="socials">{soc}</div></div>
<nav class="f-nav" aria-label="روابط التذييل"><a href="/">الرئيسية</a><a href="/#services">الخدمات</a><a href="/gallery.html">معرض الأعمال</a><a href="/pos/">نظام POS</a><a href="/posts/">المقالات</a></nav></div>
<div class="f-bottom"><span>© 2026 Eng. Ala Aldin Mohamed Khalil — جميع الحقوق محفوظة</span><span>{ico("pin")} سلطنة عُمان — صلالة</span></div></div></footer>
<div class="float-wa"><a class="fab" href="{e(WA)}" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب">{ico("wa")}</a><div class="bubble" aria-hidden="true">مرحباً 👋 كيف يمكنني مساعدتك؟</div></div>
<a class="to-top" href="#top" aria-label="العودة للأعلى">{ico("up")}</a><div class="cursor" aria-hidden="true"><i></i></div>'''

LB = f'''<dialog class="lightbox" id="lightbox" aria-label="عارض الصور"><div class="lb-stage"><img alt="" decoding="async"></div>
<button class="lb-btn lb-close" type="button" aria-label="إغلاق">{ico("close")}</button><button class="lb-btn lb-prev" type="button" aria-label="السابق">{ico("prev")}</button>
<button class="lb-btn lb-next" type="button" aria-label="التالي">{ico("next")}</button><p class="lb-cap" aria-live="polite"></p></dialog>'''

def shell(*, title, desc, path, body, active="", home=False, og="/assets/img/og-cover.jpg", otype="website", ld=(), lightbox=False, noindex=False, preload=""):
    url = BASE + path
    lds = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in ld)
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Eng. Ala Aldin Mohamed Khalil">
<meta name="theme-color" content="#0b0b0c">
<meta name="robots" content="{"noindex, nofollow" if noindex else "index, follow, max-image-preview:large"}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{otype}"><meta property="og:site_name" content="المهندس علاء الدين خليل"><meta property="og:locale" content="ar_AR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="_LZ9Qd-98uTldQ63_4aWnx4IPToBHLzxGYmKwzaS3ek">
<meta name="p:domain_verify" content="786d0c1d2143ca3bcb79cbb16fa1ff1d">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300..700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
{preload}<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css"></noscript>
<script>document.documentElement.classList.add('js')</script>
{lds}<script async src="https://www.googletagmanager.com/gtag/js?id=G-4QPEMP3ZYE"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-4QPEMP3ZYE');</script>
</head>
<body id="top">
{SPRITE}
{header(active, home)}
{body}
{footer()}
{LB if lightbox else ""}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''

def card(w, i):
    st = f'style="--i:{min(i,8)}"'
    if w["type"] == "video":
        return f'<figure class="work" {st}><video controls preload="none" playsinline poster="/{w["poster"]}" width="{w["w"]}" height="{w["h"]}" aria-label="{e(w["alt"])}"><source src="/{w["src"]}" type="video/mp4"></video></figure>'
    img = f'<img src="/{w["thumb"]}" width="{w["w"]}" height="{w["h"]}" alt="{e(w["alt"])}" loading="lazy" decoding="async">'
    if w.get("link"):
        return f'<figure class="work" {st}><a href="{e(w["link"])}" target="_blank" rel="noopener noreferrer">{img}<span class="sr-only"> (يفتح في نافذة جديدة)</span></a><figcaption aria-hidden="true">زيارة الموقع ↗</figcaption></figure>'
    return f'<figure class="work" {st}><button type="button" data-full="/{w["full"]}" data-alt="{e(w["alt"])}" aria-label="تكبير: {e(w["alt"])}">{img}</button><figcaption aria-hidden="true">{e(w["alt"])}</figcaption></figure>'

def cta(h, p):
    return f'<div class="cta reveal"><h2>{h}</h2><p>{p}</p><a class="btn btn-wa" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} تحدّث معي الآن</a></div>'

def crumbs(*items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items,1)]}

# ============ الرئيسية ============
def home():
    first = D["categories"][0]["id"]
    tabs = "".join(f'<button class="tab" role="tab" id="tab-{c["id"]}" data-cat="{c["id"]}" aria-selected="{"true" if c["id"]==first else "false"}" aria-controls="works-grid" tabindex="{0 if c["id"]==first else -1}" type="button">{e(c["label"])}</button>' for c in D["categories"])
    grid = "".join(card(w,i) for i,w in enumerate([w for w in D["works"] if w["cat"]==first]))
    sv = [("palette","التصميم الجرافيكي","شعارات مبتكرة وهويات بصرية متكاملة للمؤسسات، إضافةً إلى الإعلانات وبطاقات الأعمال."),
          ("video","الإنتاج والمونتاج","فيديوهات موشن جرافيك، ومونتاج احترافي، وإعلانات CGI ثلاثية الأبعاد."),
          ("code","البرمجة والمواقع","مواقع وتطبيقات ويب متجاوبة بتجربة استخدام مدروسة، ومتاجر إلكترونية وأنظمة ذكية.")]
    cards = "".join(f'<article class="service reveal" style="--i:{i}"><div class="ico">{ico(ic)}</div><h3>{t}</h3><p>{d}</p></article>' for i,(ic,t,d) in enumerate(sv))
    cards += f'<article class="service featured reveal" style="--i:3"><span class="tag">برنامج جاهز</span><div class="ico">{ico("calc")}</div><h3>نظام المحاسبة ونقطة البيع POS</h3><p>إدارة المبيعات والمخزون والفواتير في محلك أو شركتك بواجهة بسيطة، وبدون اشتراك شهري أو سنوي.</p><a class="service-link" href="/pos/">اكتشف النظام {ico("arrow")}</a></article>'
    body = f'''<main id="main">
<section class="hero"><div class="wrap hero-grid">
<div class="intro"><span class="eyebrow">مهندس برمجيات ومصمم جرافيك · صلالة، سلطنة عُمان</span>
<h1>هويتك الرقمية <em>تُبنى</em> بعقل مهندس وعين مصمم</h1>
<p class="lead">أصمّم الشعارات والهويات البصرية، وأبني المواقع والأنظمة، وأنتج الفيديو والموشن جرافيك — لتظهر علامتك بالمستوى الذي تستحقه.</p>
<div class="actions"><a class="btn btn-wa" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} ابدأ مشروعك عبر واتساب</a><a class="btn" href="#portfolio">تصفّح الأعمال {ico("arrow","icon go")}</a></div>
<ul class="facts" aria-label="نبذة سريعة"><li>{ico("check")} 13 عاماً من صناعة المحتوى التقني على يوتيوب</li><li>{ico("check")} تصميم وبرمجة وإنتاج مرئي في مكان واحد</li></ul></div>
<div class="hero-art"><img class="mascot" src="/assets/img/mascot-720.webp" srcset="/assets/img/mascot-360.webp 360w, /assets/img/mascot-720.webp 720w" sizes="(max-width:900px) 240px, 340px" width="605" height="733" alt="شعار شجرة المعلومات: حاسوب بكسل تنمو منه شجرة" fetchpriority="high" decoding="async"><span class="chip c1">تصميم</span><span class="chip c2">برمجة</span><span class="chip c3">موشن</span></div>
</div></section>
<section aria-labelledby="yt-t"><div class="wrap"><div class="yt reveal"><div class="yt-info"><div class="yt-badge">{ico("yt")}</div><div><h2 id="yt-t">قناة شجرة المعلومات</h2><p>شروحات تقنية ودروس تصميم على يوتيوب منذ 13 عاماً. اشترك لتصلك أحدث الدروس فور نشرها.</p></div></div>
<a class="btn btn-yt" href="https://www.youtube.com/user/TheTreeinformation?sub_confirmation=1" target="_blank" rel="noopener noreferrer">اشترك في القناة</a></div></div></section>
<section class="section" id="services" aria-labelledby="sv-t"><div class="wrap"><div class="head reveal"><span class="eyebrow">الخدمات</span><h2 id="sv-t">كل ما تحتاجه علامتك، من مصدر واحد</h2><p>حلول بصرية وبرمجية تجمع بين دقة الهندسة وجمال التصميم.</p></div><div class="services">{cards}</div></div></section>
<section class="section" id="portfolio" aria-labelledby="pf-t" style="padding-top:0"><div class="wrap"><div class="head reveal"><span class="eyebrow">الأعمال</span><h2 id="pf-t">أعمال حقيقية لعلامات في سلطنة عُمان</h2><p>نماذج مختارة من التصميم والمواقع والفيديو. اضغط على أي عمل لتكبيره، أو <a class="link-gold" href="/gallery.html">تصفّح المعرض كاملاً</a>.</p></div>
<div id="works-app" data-scope><div class="tabs" role="tablist" aria-label="أقسام الأعمال">{tabs}</div><div class="works" id="works-grid" role="tabpanel" aria-labelledby="tab-{first}" tabindex="-1">{grid}</div></div></div></section>
<section class="section" style="padding-top:0" aria-label="تواصل"><div class="wrap">{cta("لديك فكرة؟ لنحوّلها إلى علامة تتحدث عنك","أخبرني بما تحتاجه عبر واتساب، ونبدأ من هناك.")}</div></section>
</main>'''
    ld = [{"@context":"https://schema.org","@type":"Person","name":"علاء الدين خليل","alternateName":["Alaa Eldin Khalil","Eng. Ala Aldin Khalil"],"jobTitle":"مهندس برمجيات ومصمم جرافيك","url":BASE+"/","image":BASE+"/assets/img/alaa-khalil.jpg","telephone":"+96877267075","description":"مهندس حاسوب ومصمم جرافيك في صلالة، متخصص في تطوير المواقع الإلكترونية وتصميم الهويات البصرية وتجربة المستخدم UI/UX.","address":{"@type":"PostalAddress","addressLocality":"صلالة","addressRegion":"ظفار","addressCountry":"OM"},"knowsAbout":["تصميم الشعارات","الهوية البصرية","تطوير المواقع","موشن جرافيك","UI/UX"],"sameAs":SAMEAS},
          {"@context":"https://schema.org","@type":"WebSite","name":"المهندس علاء الدين خليل","url":BASE+"/","inLanguage":"ar"}]
    pre = '<link rel="preload" as="image" href="/assets/img/mascot-720.webp" imagesrcset="/assets/img/mascot-360.webp 360w, /assets/img/mascot-720.webp 720w" imagesizes="(max-width:900px) 240px, 340px" fetchpriority="high">\n'
    return shell(title="المهندس علاء الدين خليل | تصميم جرافيك ومواقع وأنظمة في صلالة",
        desc="مهندس برمجيات ومصمم جرافيك في صلالة: شعارات وهويات بصرية، تطوير مواقع ومتاجر، موشن جرافيك ومونتاج، ونظام محاسبة POS. تصفّح الأعمال وابدأ مشروعك.",
        path="/", body=body, home=True, ld=ld, lightbox=True, preload=pre)

# ============ المعرض ============
def gallery():
    chips = "".join(f'<a class="tab" href="#{c["id"]}">{e(c["label"])}</a>' for c in D["categories"] if any(w["cat"]==c["id"] for w in D["works"]))
    secs = ""
    for c in D["categories"]:
        ws = [w for w in D["works"] if w["cat"]==c["id"]]
        if ws: secs += f'<section id="{c["id"]}" aria-labelledby="h-{c["id"]}"><div class="head reveal" style="margin-bottom:1.5rem"><h2 id="h-{c["id"]}" style="margin:0;font-size:1.7rem">{e(c["label"])}</h2></div><div class="works" data-scope>{"".join(card(w,i) for i,w in enumerate(ws))}</div></section>'
    body = f'''<main id="main"><div class="wrap page-hero"><span class="eyebrow">معرض الأعمال</span><h1>أعمال التصميم الجرافيكي والهويات البصرية</h1>
<p>شعارات، كورنرات وبوثات، أكواب وبوكسات، إعلانات ومنشورات، مواقع وفيديوهات — نماذج من أعمال المهندس علاء الدين خليل. اضغط على أي صورة لتكبيرها.</p><div class="tabs" style="margin-top:1.75rem" aria-label="الانتقال إلى قسم">{chips}</div></div>
<div class="wrap" style="display:grid;gap:3.5rem">{secs}</div><div class="wrap" style="margin-top:5rem">{cta("أعجبك ما رأيت؟","أخبرني عن مشروعك عبر واتساب ونبدأ العمل عليه.")}</div></main>'''
    ld = [{"@context":"https://schema.org","@type":"ImageGallery","name":"معرض أعمال التصميم — علاء الدين خليل","url":BASE+"/gallery.html","inLanguage":"ar","author":{"@type":"Person","name":"علاء الدين خليل","url":BASE+"/"}}, crumbs(("الرئيسية","/"),("معرض الأعمال","/gallery.html"))]
    return shell(title="معرض الأعمال | تصميم شعارات وهويات ومواقع — علاء الدين خليل",
        desc="معرض أعمال المهندس علاء الدين خليل في صلالة: تصميم شعارات وهويات بصرية، كورنر وبوث، أكواب وبوكسات، إعلانات ومنشورات، مواقع إلكترونية وفيديوهات موشن.",
        path="/gallery.html", body=body, active="gallery", ld=ld, lightbox=True)

# ============ 404 ============
def p404():
    body = f'''<main id="main" class="notfound"><div><img src="/assets/img/mascot-360.webp" width="130" height="157" alt="" style="margin:0 auto 1rem;image-rendering:pixelated"><div class="code" aria-hidden="true">404</div>
<h1>عذراً، يبدو أنك تهت في مدار خاطئ!</h1><p>الصفحة التي تبحث عنها غير موجودة في نظامنا الشمسي.</p><a class="btn btn-gold" href="/">العودة للمحطة الرئيسية {ico("arrow","icon go")}</a></div></main>'''
    return shell(title="404 — فقدنا الاتصال في الفضاء | spacenll.com", desc="الصفحة المطلوبة غير موجودة. عد إلى الصفحة الرئيسية لموقع المهندس علاء الدين خليل.", path="/404.html", body=body, noindex=True)

# ============ POS ============
def pos_images():
    src = {"pos":"pos/img/pos.png","c1":"pos/img/خشب_كافيه.jpg","c2":"pos/img/مطعم_بيت_الياسمين.png","c3":"pos/img/كيريزي_بوس.jpg","c4":"pos/img/اورجانيك.jpg","c5":"pos/img/سيجت.jpg"}
    out = {}
    for k,p in src.items():
        im = Image.open(p).convert("RGB")
        for tag,w,q in (("s",640,78),("l",1600,82)):
            r = im.copy(); r.thumbnail((w,w*3)); f = f"pos/img/{k}-{tag}.webp"; r.save(f,"WEBP",quality=q,method=6); out[(k,tag)] = (f, *r.size)
    return out

def pos():
    I = pos_images()
    feats = ["واجهة بسيطة وسهلة الاستخدام","إدارة المخزون والمبيعات والفواتير","تخصيص ألوان الواجهة","متعدد اللغات","سريع، مستدام، وسهل الاستخدام","نسخ احتياطي واستعادة","لا يحتاج إلى إنترنت","تقارير PDF + رسوم بيانية","يدعم الضرائب وتحديد الصلاحيات","بدون اشتراك سنوي أو شهري"]
    fl = "".join(f'<li>{ico("check")}<span>{t}</span></li>' for t in feats) + '<li>' + ico("check") + '<span>والمزيد…</span></li>'
    cl = [("c1","خشب كافيه — السعادة"),("c2","مطعم بيت الياسمين — صلالة"),("c3","كريزي بوس — السعادة"),("c4","أورجانيك — السعادة"),("c5","سيتي مول — السعادة")]
    clients = "".join(f'<figure class="reveal" style="--i:{i}"><button type="button" data-full="/{I[(k,"l")][0]}" data-alt="{e(n)}" aria-label="تكبير: {e(n)}"><img src="/{I[(k,"s")][0]}" width="{I[(k,"s")][1]}" height="{I[(k,"s")][2]}" alt="{e(n)}" loading="lazy" decoding="async"></button><figcaption>{e(n)}</figcaption></figure>' for i,(k,n) in enumerate(cl))
    pw, ph = I[("pos","l")][1:]
    body = f'''<main id="main">
<section class="hero"><div class="wrap hero-grid" style="grid-template-columns:1fr 1.1fr"><div class="intro"><span class="eyebrow">هل تفاجأت بأسعار برامج المحاسبة المرتفعة؟</span>
<h1>برنامج نقطة بيع <em>متكامل</em> لمحلك، بسعر يناسبك</h1><p class="lead">برنامج POS قوي ومضمون لإدارة المبيعات والمخزون والفواتير، يعمل دون إنترنت وبدون أي اشتراك شهري أو سنوي.</p>
<div class="actions"><a class="btn btn-gold" href="#pricing">احصل عليه الآن {ico("arrow","icon go")}</a><a class="btn btn-wa" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} اسأل عبر واتساب</a></div></div>
<div class="pos-shot" data-scope><button type="button" style="display:block;width:100%;padding:0;border:0;background:none" data-full="/{I[("pos","l")][0]}" data-alt="واجهة برنامج المحاسبة ونقطة البيع POS" aria-label="تكبير صورة واجهة البرنامج"><img src="/{I[("pos","l")][0]}" width="{pw}" height="{ph}" alt="واجهة برنامج المحاسبة ونقطة البيع POS" fetchpriority="high" decoding="async"></button></div></div></section>
<section class="section" aria-labelledby="f-t"><div class="wrap"><div class="head reveal"><span class="eyebrow">المميزات</span><h2 id="f-t">كل ما يحتاجه محلك في برنامج واحد</h2></div><ul class="checks reveal">{fl}</ul></div></section>
<section class="section" style="padding-top:0" aria-labelledby="c-t"><div class="wrap" data-scope><div class="head reveal"><span class="eyebrow">العملاء</span><h2 id="c-t">بعض من عملائنا</h2><p>محلات ومطاعم في ظفار تعتمد على النظام في عملها اليومي.</p></div><div class="clients">{clients}</div></div></section>
<section class="section" id="pricing" style="padding-top:0" aria-labelledby="p-t"><div class="wrap"><div class="cta reveal"><span class="eyebrow">السعر</span><h2 id="p-t" style="margin-top:.6rem">السعر الآن</h2>
<div class="price"><strong>150</strong>{ico("omr","icon")}<span class="sr-only">ريال عماني</span></div>
<p>لطلب البرنامج، املأ <a class="link-gold" href="https://forms.gle/HFtnuotEb2N3WGb38" target="_blank" rel="noopener">النموذج</a> أو تواصل معنا مباشرة عبر واتساب. لمتابعة أخبار النظام: <a class="link-gold" href="https://www.instagram.com/pos2oman/" target="_blank" rel="noopener">pos2oman@</a></p>
<a class="btn btn-wa" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} اطلب البرنامج عبر واتساب</a></div></div></section></main>'''
    ld = [{"@context":"https://schema.org","@type":"SoftwareApplication","name":"برنامج المحاسبة ونقطة البيع POS","applicationCategory":"BusinessApplication","operatingSystem":"Windows","inLanguage":"ar","image":BASE+"/pos/img/pos-l.webp","offers":{"@type":"Offer","price":"150","priceCurrency":"OMR","availability":"https://schema.org/InStock"},"author":{"@type":"Person","name":"علاء الدين خليل","url":BASE+"/"}}, crumbs(("الرئيسية","/"),("نظام POS","/pos/"))]
    return shell(title="برنامج محاسبة ونقطة بيع POS في صلالة | بدون اشتراك — 150 ر.ع",
        desc="برنامج محاسبة ونقطة بيع في صلالة يدعم الفواتير والتقارير والضرائب وإدارة المبيعات والمخزون. يعمل دون إنترنت وبدون اشتراك — مثالي للمحلات والمطاعم والمشاريع الصغيرة.",
        path="/pos/", body=body, active="pos", ld=ld, lightbox=True, og="/pos/img/pos-l.webp")

# ============ المقال ============
def post():
    pre = lambda s: f'<pre><code>{e(s.strip(chr(10)))}</code></pre>'
    demo = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",          // يخبر جوجل أننا نستخدم معيار Schema.org
  "@type": "Article",                        // يخبر جوجل أن الصفحة مقالة
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.com/seo"         // رابط المقال الرئيسي
  },
  "headline": "ما هو SEO ولماذا هو مهم؟",     // عنوان المقال (يجب أن يطابق H1)
  "description": "تعرف على مفهوم SEO وأهميته لموقعك...", // ملخص المقال
  "image": "https://example.com/seo.jpg",    // صورة الغلاف
  "author": {
    "@type": "Person",
    "name": "Eng. Ala Aldin Khalil",         // اسم الكاتب
    "url": "https://example.com"             // رابط الكاتب
  },
  "datePublished": "2026-01-10",             // تاريخ النشر
  "dateModified": "2026-01-10",              // تاريخ التعديل
  "inLanguage": "ar"                         // لغة المقال
}
</script>'''
    body = f'''<main id="main"><article><header class="wrap page-hero" style="max-width:46rem"><span class="eyebrow">مقالات · SEO</span><h1>ما هو SEO ولماذا هو مهم؟</h1>
<div class="meta"><span>بقلم: Eng. Ala Aldin Khalil</span><time datetime="2026-01-10">10 يناير 2026</time><a class="link-gold" href="https://www.youtube.com/@theinfostree" target="_blank" rel="noopener noreferrer">قناتي على يوتيوب</a></div></header>
<div class="wrap prose"><p>SEO (تحسين محركات البحث) هو الأساس لنجاح أي موقع إلكتروني حديث، حيث يساعدك على الظهور في النتائج الأولى لمحركات البحث وجذب عملاء حقيقيين بدون إعلانات مدفوعة. في هذا المقال أشاركك أهم ممارسات SEO العملية التي أطبقها في مشاريعي.</p>
<h2>1. تحسين Meta Tags</h2><p>الـ Meta Tags تعرّف جوجل على محتوى الصفحة وتزيد معدل النقر.</p>
{pre('<title>أفضل استراتيجيات SEO لعام 2026 | Eng. Ala Aldin Khalil</title>' + chr(10) + '<meta name="description" content="دليل عملي لتحسين SEO وزيادة زيارات موقعك.">')}
<h2>2. تحسين سرعة الموقع</h2><p>يُضاف داخل وسم <code>head</code>:</p>{pre('<link rel="preconnect" href="https://fonts.googleapis.com">')}
<h2>3. تحسين الروابط والصور</h2><p>أضف الوسم <code>loading="lazy"</code> مع <code>alt</code> يصف الصورة:</p>{pre('<a href="/seo-guide">دليل SEO</a>' + chr(10) + '<img src="seo.jpg" loading="lazy" alt="أفضل استراتيجيات SEO">')}
<h2>4. إضافة وسم Schema.org</h2><p>يُضاف قبل إغلاق وسم <code>head</code>:</p>{pre(demo)}
<h2>الخلاصة</h2><ul><li>Meta Tags قوية = ظهور أفضل</li><li>سرعة الموقع عامل ترتيب أساسي</li><li>روابط وصور محسنة لمحركات البحث</li><li>Structured Data لنتائج غنية</li></ul>
<div class="cta" style="margin-top:3rem;text-align:start;padding:2rem"><h2 style="font-size:1.4rem;margin:0 0 .5rem;max-width:none">هل تريد تحسين موقعك والظهور في نتائج جوجل؟</h2><p style="margin:0 0 1.2rem">تواصل معي وسأساعدك في بناء موقع سريع وجاهز لمحركات البحث.</p><a class="btn btn-wa" href="{e(WA)}" target="_blank" rel="noopener">{ico("wa")} تواصل معي الآن</a></div></div></article></main>'''
    ld = [{"@context":"https://schema.org","@type":"Article","mainEntityOfPage":{"@type":"WebPage","@id":BASE+"/posts/"},"headline":"ما هو SEO ولماذا هو مهم؟","description":"تعرف على مفهوم SEO وأهميته لموقعك، مع أفضل ممارسات تحسين محركات البحث وأمثلة عملية.","image":BASE+"/posts/seo.jpg","author":{"@type":"Person","name":"Eng. Ala Aldin Khalil","url":BASE+"/","sameAs":SAMEAS},"publisher":{"@type":"Organization","name":"شجرة المعلومات","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/assets/img/mascot-720.webp"}},"datePublished":"2026-01-10","dateModified":"2026-01-10","inLanguage":"ar"}, crumbs(("الرئيسية","/"),("المقالات","/posts/"))]
    return shell(title="ما هو SEO ولماذا هو مهم؟ | شجرة المعلومات", desc="تعرف على مفهوم SEO وأهميته لموقعك، مع أفضل ممارسات تحسين محركات البحث وأمثلة عملية على Meta Tags وسرعة الموقع وSchema.",
        path="/posts/", body=body, ld=ld, otype="article", og="/posts/seo.jpg")

def write(p, t):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p,"w",encoding="utf-8",newline="\n").write(t); print("wrote", p, f"{len(t)/1024:.1f}KB")

if __name__ == "__main__":
    write("index.html", home()); write("gallery.html", gallery()); write("404.html", p404()); write("pos/index.html", pos()); write("posts/index.html", post())
    write("pages/gallery.html", '<!DOCTYPE html>\n<html lang="ar" dir="rtl"><head><meta charset="UTF-8"><title>معرض الأعمال</title><link rel="canonical" href="https://spacenll.com/gallery.html"><meta http-equiv="refresh" content="0; url=/gallery.html"><meta name="robots" content="noindex"></head><body><p><a href="/gallery.html">انتقل إلى معرض الأعمال</a></p></body></html>\n')
