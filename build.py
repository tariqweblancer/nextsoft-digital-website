#!/usr/bin/env python3
"""Generate the NextSoft Digital production website (real multi-page static site).
Run: python3 build.py   -> writes *.html, sitemap.xml, robots.txt, _headers into this folder.
"""
import json
import os
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nextsoftdigital.pages.dev"
WA = "https://wa.me/923453302216"
GMAIL = "nextsoftdigital@gmail.com"
FB = "https://www.facebook.com/profile.php?id=61565967191502"
IG = "https://www.instagram.com/nextsoftdigital/"
WA_DISPLAY = "+92 345 3302216"


def wa_link(text):
    return WA + "?text=" + urllib.parse.quote(text, safe="")


SERVICES = [
    ("ai-commercial-video-ads", "AI Commercial Video Advertisements",
     "Cinematic, scroll-stopping video ads made with AI — written, voiced and edited for your business, ready to run on Facebook, Instagram and TikTok."),
    ("ai-ugc-product-ads", "AI UGC Product Advertisements",
     "Natural, user-style product videos that feel real — perfect for perfumes, cosmetics, food and everyday products."),
    ("cinematic-product-videos", "Cinematic Product Videos",
     "Slow, premium product films with rich detail and lighting that make your product look expensive — and worth buying."),
    ("social-media-reels", "Social Media Reels and Short Clips",
     "Short vertical videos made for Reels and TikTok — hooks, captions and pacing built to hold attention."),
    ("professional-video-editing", "Professional Video Editing",
     "Clean, polished edits of your own footage — colour, sound, captions and pacing handled end to end."),
    ("graphic-design", "Graphic Design",
     "Posters, menus, price lists and social media designs in your brand colours — ready to print or post."),
    ("social-media-posts", "Social Media Promotional Posts",
     "Ready-to-post designs and captions for offers, launches and announcements — with your WhatsApp number on every post."),
    ("website-development", "Website Development",
     "Fast, mobile-friendly business websites that show your work, take enquiries and bring customers to your WhatsApp."),
    ("ecommerce-websites", "E-commerce Website Development",
     "Online stores with product pages, orders and payment options — so customers can buy from you any time."),
    ("shop-management-software", "Shop and Business Management Software (POS)",
     "Simple billing, stock and sales software for shops and small businesses — built around how you actually work."),
    ("facebook-instagram-ads", "Facebook and Instagram Advertising Services",
     "Ad campaigns set up and managed for you — the right audience, the right offer, and leads straight to your WhatsApp."),
]

# Portfolio scope (user correction 2026-12-06 21:15 PKT): show ONLY reels 001-010
# (the original single-industry set) on the site for now. Reels 011-020 stay in
# REELS below so they can be added later by extending SHOWN_REELS — no rebuild
# of the grid/filter code is needed. Do NOT claim "20+ reels" anywhere on site.
# NOTE (user, 2026-12-06): the NEXT batch of reels will include dedicated reels
# for POS (Shop/Business Management Software) and Web Development — not made yet.
SHOWN_REELS = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

# (num, title, industry, category, duration_seconds)
REELS = [
    (1, "Why Aren't Customers Coming?", "Burger Restaurant", "food", 28),
    (2, "Luxury House Tour", "Real Estate", "realestate", 29),
    (3, "3 Mistakes That Kill Your Ads", "Marketing Tips", "education", 35),
    (4, "New Phone Launch", "Mobile & Electronics", "tech", 28),
    (5, "Luxury Perfume Ad", "Perfume & Beauty", "beauty", 30),
    (6, "Photo vs AI Ad — Before / After", "AI Ad Comparison", "direct", 30),
    (7, "Weekly Deals", "Grocery & Daily Needs", "services", 29),
    (8, "Why Your Business Needs a Website", "Websites & Online Presence", "education", 31),
    (9, "Eid Collection Launch", "Fashion", "beauty", 29),
    (10, "Get Your AI Ad Today", "Direct Ad", "direct", 30),
    (11, "Admissions Open", "Schools, Colleges & Academies", "education", 32),
    (12, "Hungry Customers?", "Food — Burger, Pizza & Chai Dhaba", "food", 34),
    (13, "Want to Sell Your Property?", "Real Estate — House, Plot & Plaza", "realestate", 32),
    (14, "New Stock Arrived", "Tech — Mobile, Laptop & Electronics", "tech", 32),
    (15, "A Fragrance to Remember", "Beauty — Perfume, Cosmetics & Skincare", "beauty", 33),
    (16, "Fresh Deals Every Week", "Daily Needs — Grocery, Bakery & Meat", "services", 32),
    (17, "New Collection", "Fashion — Clothing, Shoes & Watches", "beauty", 30),
    (18, "No Website, No Growth", "Digital — Website, E-commerce & POS", "tech", 35),
    (19, "Why Are Bookings Low?", "Services — Salon, Gym & Clinic", "services", 33),
    (20, "5 Businesses, 1 Solution", "Direct Ad", "direct", 34),
]

CATEGORIES = [
    ("all", "All Work"), ("food", "Food & Restaurants"), ("realestate", "Real Estate"),
    ("tech", "Tech & Mobile"), ("beauty", "Beauty & Fashion"), ("education", "Education"),
    ("services", "Services & Daily Needs"), ("direct", "Direct Ads"),
]

ICONS = {
    "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="5" width="15" height="14" rx="2"/><path d="M17 10l5-3v10l-5-3z"/></svg>',
    "ugc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/></svg>',
    "cinema": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 5h18v14H3z"/><path d="M7 5v14M17 5v14M3 10h4M3 14h4M17 10h4M17 14h4"/></svg>',
    "reels": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M10 9l5 3-5 3z"/></svg>',
    "edit": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 013 3L7 19l-4 1 1-4z"/></svg>',
    "design": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 010 18c-1.5 0-2-.8-1.5-2 .5-1-.5-2-1.5-2S7 16 7 14.5 8 12 9.5 12 12 11 12 9.5 11.5 7 12 6.5 12 3 12 3z"/><circle cx="9" cy="10" r="1" fill="currentColor"/><circle cx="14" cy="8" r="1" fill="currentColor"/><circle cx="15" cy="13" r="1" fill="currentColor"/></svg>',
    "posts": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 12h8M8 8h8M8 16h5"/></svg>',
    "web": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14 0 18M12 3c-3 3.5-3 14 0 18"/></svg>',
    "shop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 7h12l1 13H5z"/><path d="M9 7a3 3 0 016 0"/></svg>',
    "pos": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h4M7 13h10M7 17h6"/></svg>',
    "ads": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 11l18-8-8 18-2.5-7.5z"/></svg>',
}
SERVICE_ICONS = ["video", "ugc", "cinema", "reels", "edit", "design", "posts", "web", "shop", "pos", "ads"]

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5.1-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.6-6.1c-.3-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.3-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4 0-.5.2-.8l.4-.5c.1-.2.1-.3 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.9 2.9 4.5 4 .6.3 1.1.4 1.5.6.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'
CHECK_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7h2.4l.4-3h-2.8V9.1c0-.9.3-1.5 1.6-1.5H16.6V4.9c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4V11H7.8v3h2.4v7h3.3z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg>'

NAV = [
    ("index.html", "Home"), ("services.html", "Services"), ("portfolio.html", "Work"),
    ("about.html", "About"), ("packages.html", "Packages"), ("faq.html", "FAQ"),
    ("contact.html", "Contact"),
]


def json_ld(page_url, extra_offers=True):
    offers = []
    if extra_offers:
        for _slug, name, desc in SERVICES:
            offers.append({"@type": "Offer", "name": name, "description": desc})
    data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "NextSoft Digital",
        "slogan": "Creative Ideas. Digital Impact.",
        "url": page_url,
        "logo": BASE + "/assets/img/logo-mark.webp",
        "image": BASE + "/assets/img/poster-grow-business.webp",
        "description": "NextSoft Digital creates AI video ads, cinematic product videos, social media reels and websites for businesses in Pakistan and worldwide.",
        "founder": {"@type": "Person", "name": "Tariq Mahmood"},
        "areaServed": [{"@type": "Country", "name": "Pakistan"}, {"@type": "Place", "name": "Worldwide"}],
        "priceRange": "$49-$499",
        "telephone": "+92-345-3302216",
        "email": GMAIL,
        "sameAs": [FB, IG],
    }
    if offers:
        data["makesOffer"] = offers
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2) + '\n</script>'


def head(page, title, desc, canonical, h1_is_home=False):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NextSoft Digital">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_PK">
<meta property="og:image" content="{BASE}/assets/img/poster-grow-business.webp">
<meta property="og:image:alt" content="NextSoft Digital — Grow Your Business with Our Digital Solutions">
<meta name="theme-color" content="#071A33">
<link rel="icon" href="/assets/img/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/sora-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/manrope-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css">
{json_ld(canonical)}
</head>
"""


def header(active):
    links = "".join(
        f'<li><a href="{href}"' + (f' aria-current="page"' if href == active else '') + f'>{label}</a></li>'
        for href, label in NAV
    )
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="topbar"><div class="wrap">
<p class="topbar-msg"><span class="tb-long">Now booking new projects — message us on WhatsApp today</span><span class="tb-short">Now booking new projects</span></p>
<div class="topbar-contacts">
<a href="{wa_link('Hello NextSoft Digital! I want to discuss a project.')}">{WA_SVG}<span>{WA_DISPLAY}</span></a>
<a class="tb-mail" href="mailto:{GMAIL}">{MAIL_SVG}<span>{GMAIL}</span></a>
<a href="{FB}" target="_blank" rel="noopener" aria-label="NextSoft Digital on Facebook">{FB_SVG}<span>Facebook</span></a>
<a href="{IG}" target="_blank" rel="noopener" aria-label="NextSoft Digital on Instagram">{IG_SVG}<span>Instagram</span></a>
</div></div></div>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html" aria-label="NextSoft Digital — home">
<picture><source srcset="/assets/img/logo-mark.webp" type="image/webp"><img src="/assets/img/logo-mark.webp" alt="NextSoft Digital logo" width="46" height="46"></picture>
<span class="brand-name">NEXTSOFT<small>DIGITAL</small></span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav class="main-nav" id="primary-nav" aria-label="Main navigation"><ul>{links}</ul></nav>
<a class="btn btn-whatsapp btn-sm header-cta" href="{wa_link('Hello NextSoft Digital! I want a video ad for my business.')}">{WA_SVG}WhatsApp Us</a>
</div></header>
<main id="main">
"""


def footer():
    svc_links = "".join(
        f'<li><a href="services.html#{slug}">{name}</a></li>'
        for slug, name, _ in SERVICES[:6]
    )
    return f"""</main>
<footer class="site-footer"><div class="wrap footer-grid">
<div class="footer-brand">
<picture><source srcset="/assets/img/logo-mark.webp" type="image/webp"><img src="/assets/img/logo-mark.webp" alt="NextSoft Digital logo" width="52" height="52" loading="lazy"></picture>
<h4>NextSoft Digital</h4>
<p>Creative Ideas. Digital Impact.</p>
<p>AI video ads, reels, websites and digital services for businesses in Pakistan and worldwide.</p></div>
<div><h4>Explore</h4><ul>
<li><a href="index.html">Home</a></li><li><a href="services.html">Services</a></li>
<li><a href="portfolio.html">Our Work</a></li><li><a href="about.html">About</a></li>
<li><a href="packages.html">Packages</a></li><li><a href="faq.html">FAQ</a></li>
<li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Services</h4><ul>{svc_links}</ul></div>
<div><h4>Contact</h4><ul>
<li><a href="{wa_link('Hello NextSoft Digital!')}">WhatsApp: {WA_DISPLAY}</a></li>
<li><a href="mailto:{GMAIL}">Email: {GMAIL}</a></li>
<li><a href="{FB}" target="_blank" rel="noopener">Facebook: NextSoft Digital</a></li>
<li><a href="{IG}" target="_blank" rel="noopener">Instagram: @nextsoftdigital</a></li>
<li>Pakistan &amp; worldwide — serving businesses online</li></ul>
<p>Message us on WhatsApp for a free consultation and a clear quote.</p></div>
</div>
<div class="footer-bottom"><div class="wrap">
<span>© <span id="year">2026</span> NextSoft Digital. All rights reserved.</span>
<span>All portfolio videos are sample ads produced by NextSoft Digital.</span>
</div></div></footer>
<a class="wa-float" href="{wa_link('Hello NextSoft Digital! I want to discuss a project.')}" aria-label="Chat with NextSoft Digital on WhatsApp">{WA_SVG}</a>
<div class="modal" id="media-modal" role="dialog" aria-modal="true" aria-label="Media viewer">
<div class="modal-box">
<button class="modal-close" type="button" aria-label="Close viewer"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<video controls playsinline preload="none"></video>
<img alt="" hidden>
<div class="modal-title"></div>
</div></div>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""


def cta_banner():
    return f"""<section class="section"><div class="wrap"><div class="cta-banner reveal">
<h2>Let's Discuss Your Business Goals</h2>
<p>Tell us about your business and what you want to promote. We will reply with ideas, a clear quote and a sample plan — no obligation.</p>
<div class="hero-actions">
<a class="btn btn-whatsapp" href="{wa_link('Hello NextSoft Digital! I want to discuss my business goals.')}">{WA_SVG}Chat on WhatsApp</a>
<a class="btn btn-outline" href="mailto:{GMAIL}" style="border-color:#fff;color:#fff;background:transparent">Email Us</a>
</div></div></div></section>"""


def service_cards(full=False):
    out = []
    for i, (slug, name, desc) in enumerate(SERVICES):
        icon = ICONS[SERVICE_ICONS[i]]
        wa = wa_link(f"Hello NextSoft Digital! I need {name} for my business. Please share details and a quote.")
        out.append(f"""<article class="card reveal" id="{slug}">
<div class="icon-tile">{icon}</div>
<h3>{name}</h3><p>{desc}</p>
<div class="card-actions">
<a class="btn btn-primary btn-sm" href="contact.html?service={slug}">Get a Quote</a>
<a class="btn btn-outline btn-sm" href="{wa}">Ask on WhatsApp</a>
</div></article>""")
    return '<div class="grid-3">' + "\n".join(out) + "</div>"


def reel_card(num, title, industry, cat, dur):
    return f"""<button type="button" class="work-card reveal" data-kind="video" data-reel="reel-{num:03d}"
data-src="/assets/videos/reel-{num:03d}.mp4" data-poster="/assets/img/thumb-{num:03d}.webp"
data-title="Sample Ad {num:02d} — {title}" data-category="{cat}">
<span class="work-thumb"><img src="/assets/img/thumb-{num:03d}.webp" alt="Thumbnail for sample ad: {title}" width="540" height="960" loading="lazy">
<span class="play-badge" aria-hidden="true"><span>{PLAY_SVG}</span></span>
<span class="duration">{dur}s</span></span>
<span class="work-meta"><h3>{title}</h3><p>{industry} · Sample Ad {num:02d}</p></span></button>"""


def write(name, content):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content), "bytes")

# ---------------------------------------------------------------- pages
def page_home():
    featured = [1, 2, 4, 5, 8, 9]
    cards = "\n".join(
        reel_card(n, t, ind, c, d) for n, t, ind, c, d in REELS if n in featured
    )
    return (
        head("index.html", "NextSoft Digital — AI Video Ads, Reels & Websites for Businesses Worldwide",
             "NextSoft Digital creates AI video ads, cinematic product videos, social media reels and websites for businesses in Pakistan and worldwide. Watch 10 sample ads and get a quote on WhatsApp.",
             BASE + "/")
        + header("index.html")
        + f"""<section class="hero"><div class="wrap"><div class="hero-grid">
<div>
<span class="hero-badge"><span class="dot" aria-hidden="true"></span>AI Video Ads · Websites · Digital Growth</span>
<h1>Creative Ideas.<br><span class="gold-underline">Digital Impact.</span></h1>
<p class="lead">NextSoft Digital creates AI video ads, cinematic product videos, reels and websites that help businesses get noticed — and get customers on WhatsApp, in Pakistan and worldwide.</p>
<div class="hero-actions">
<a class="btn btn-whatsapp" href="{wa_link('Hello NextSoft Digital! I want a video ad for my business.')}">{WA_SVG}Chat on WhatsApp</a>
<a class="btn btn-primary" href="portfolio.html">View Our Work</a>
</div>
<ul class="hero-points">
<li>{CHECK_SVG}10 sample video ads ready to watch</li>
<li>{CHECK_SVG}11 services under one roof</li>
<li>{CHECK_SVG}Replies on WhatsApp, same day</li>
</ul></div>
<div class="hero-media">
<div class="hero-video"><video src="/assets/videos/reel-001.mp4" poster="/assets/img/thumb-001.webp" autoplay muted loop playsinline aria-label="Sample video ad for a burger restaurant, made by NextSoft Digital"></video></div>
<div class="hero-caption"><div><strong>Sample Ad — Burger Restaurant</strong><br><span>AI video ad · Urdu captions · WhatsApp CTA</span></div><span class="pill">28s</span></div>
</div></div>
<div class="stats-strip">
<div class="stat reveal"><div class="stat-num"><span data-count="10">10</span></div><div class="stat-label">Sample Video Ads</div></div>
<div class="stat reveal"><div class="stat-num"><span data-count="11">11</span></div><div class="stat-label">Services Offered</div></div>
<div class="stat reveal"><div class="stat-num"><span data-count="8">8</span></div><div class="stat-label">Industries in Samples</div></div>
</div></div></section>
<div class="trust-strip"><div class="wrap"><ul>
<li>{CHECK_SVG}Professional Quality</li><li>{CHECK_SVG}Urdu Captions Included</li>
<li>{CHECK_SVG}Fast Turnaround</li><li>{CHECK_SVG}WhatsApp Support</li><li>{CHECK_SVG}Custom-Made for Your Business</li>
</ul></div></div>
<div class="marquee" aria-hidden="true"><div class="marquee-track">
<span>Restaurants <i>◆</i></span><span>Real Estate <i>◆</i></span><span>Fashion <i>◆</i></span><span>Perfume <i>◆</i></span><span>Mobile &amp; Electronics <i>◆</i></span><span>Education <i>◆</i></span><span>E-commerce <i>◆</i></span><span>Salons &amp; Clinics <i>◆</i></span><span>Grocery &amp; Daily Needs <i>◆</i></span><span>Gyms <i>◆</i></span>
<span>Restaurants <i>◆</i></span><span>Real Estate <i>◆</i></span><span>Fashion <i>◆</i></span><span>Perfume <i>◆</i></span><span>Mobile &amp; Electronics <i>◆</i></span><span>Education <i>◆</i></span><span>E-commerce <i>◆</i></span><span>Salons &amp; Clinics <i>◆</i></span><span>Grocery &amp; Daily Needs <i>◆</i></span><span>Gyms <i>◆</i></span>
</div></div>
<section class="section section-navy"><div class="wrap">
<div class="section-head"><span class="eyebrow">Signature Service</span>
<h2>AI Video Ads — Our Signature Service</h2>
<p>One video can do what ten posts cannot: show your product, tell your story and bring the customer straight to your WhatsApp. That is what our AI video ads are built to do.</p></div>
<ul class="feature-list">
<li>{CHECK_SVG}<div><strong>Cinematic Product Shots</strong><span>Rich, detailed visuals that make your product look premium.</span></div></li>
<li>{CHECK_SVG}<div><strong>Professional Voiceover</strong><span>Clear, natural narration matched to every scene.</span></div></li>
<li>{CHECK_SVG}<div><strong>Urdu Captions on Every Scene</strong><span>Readable Nastaliq captions so the message lands even on mute.</span></div></li>
<li>{CHECK_SVG}<div><strong>WhatsApp CTA in Every Ad</strong><span>Your number on screen, so interested customers can reach you in one tap.</span></div></li>
<li>{CHECK_SVG}<div><strong>Cover Thumbnail Included</strong><span>Every video opens on a proper cover frame — never a black screen.</span></div></li>
<li>{CHECK_SVG}<div><strong>Mobile-Ready Vertical Format</strong><span>Full-screen 9:16 video made for Reels, TikTok and WhatsApp Status.</span></div></li>
</ul>
<div class="hero-actions" style="margin-top:2rem">
<a class="btn btn-gold" href="contact.html?service=ai-commercial-video-ads">Get Your Video Ad</a>
<a class="btn btn-outline" href="portfolio.html" style="border-color:#fff;color:#fff">Watch Sample Ads</a>
</div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><span class="eyebrow">What We Do</span>
<h2>Services for Every Kind of Business</h2>
<p class="lead">From a single video ad to a full online presence — pick what your business needs, or message us and we will recommend the right mix.</p></div>
{service_cards()}
</div></section>
<section class="section section-soft"><div class="wrap">
<div class="section-head"><span class="eyebrow">Featured Work</span>
<h2>Sample Ads, Made by Us</h2>
<p class="lead">Tap any video to watch it. These are sample ads we produced to show our work — they are not client projects.</p></div>
<div class="work-grid">{cards}</div>
<div style="text-align:center;margin-top:2rem"><a class="btn btn-primary" href="portfolio.html">See All 10 Sample Ads</a></div>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head center"><span class="eyebrow">How It Works</span>
<h2>From Brief to Launch in Four Steps</h2></div>
<div class="process">
<div class="step reveal"><div class="step-num">01</div><h3>Share Your Brief</h3><p>Tell us about your business, your product and the customers you want — on WhatsApp or through the contact form.</p></div>
<div class="step reveal"><div class="step-num">02</div><h3>We Create a Sample</h3><p>We script, design and produce your video ad or website, matched to your brand and your audience.</p></div>
<div class="step reveal"><div class="step-num">03</div><h3>Review &amp; Revise</h3><p>You watch the result and ask for changes. We revise until it feels right for your business.</p></div>
<div class="step reveal"><div class="step-num">04</div><h3>Launch &amp; Grow</h3><p>You receive the final files, ready to post — with captions, hashtags and a WhatsApp call to action.</p></div>
</div></div></section>
"""
        + cta_banner()
        + footer()
    )


def page_services():
    return (
        head("services.html", "Our Services — NextSoft Digital",
             "All 11 NextSoft Digital services: AI video ads, UGC product ads, cinematic product videos, reels, editing, design, websites, e-commerce, POS software and social media advertising.",
             BASE + "/services.html")
        + header("services.html")
        + f"""<section class="section"><div class="wrap">
<div class="section-head"><span class="eyebrow">What We Do</span>
<h1>Our Services</h1>
<p class="lead">Eleven services, one team, one goal: more customers for your business. Every service includes a clear quote before we start — message us on WhatsApp to discuss yours.</p></div>
{service_cards(full=True)}
</div></section>
<section class="section section-soft"><div class="wrap"><div class="section-head center">
<h2>Not Sure Which Service Fits?</h2>
<p class="lead">Tell us what you sell and who you want to reach. We will recommend the service — or the combination — that makes sense for your budget.</p></div>
<div style="text-align:center"><a class="btn btn-whatsapp" href="{wa_link('Hello NextSoft Digital! Please recommend the right service for my business.')}">{WA_SVG}Ask on WhatsApp</a></div>
</div></section>
"""
        + cta_banner()
        + footer()
    )


def page_portfolio():
    filters = "".join(
        f'<button type="button" class="filter-btn" data-filter="{slug}" aria-pressed="{"true" if slug == "all" else "false"}">{label}</button>'
        for slug, label in CATEGORIES
    )
    cards = "\n".join(reel_card(n, t, ind, c, d) for n, t, ind, c, d in REELS if n in SHOWN_REELS)
    posters = f"""<button type="button" class="work-card reveal" data-kind="image"
data-src="/assets/img/poster-website-ad.webp" data-title="Website Design Ad — Poster" data-category="tech">
<span class="work-thumb poster"><img src="/assets/img/poster-website-ad.webp" alt="Website design advertisement poster by NextSoft Digital" width="720" height="900" loading="lazy">
<span class="duration">Poster</span></span>
<span class="work-meta"><h3>Website Design Ad</h3><p>Design · Poster</p></span></button>
<button type="button" class="work-card reveal" data-kind="image"
data-src="/assets/img/poster-grow-business.webp" data-title="Grow Your Business — Official Poster" data-category="direct">
<span class="work-thumb poster"><img src="/assets/img/poster-grow-business.webp" alt="NextSoft Digital official poster — Grow Your Business with Our Digital Solutions" width="640" height="1138" loading="lazy">
<span class="duration">Poster</span></span>
<span class="work-meta"><h3>Grow Your Business</h3><p>Brand · Official Poster</p></span></button>"""
    return (
        head("portfolio.html", "Our Work — 10 Sample Video Ads | NextSoft Digital",
             "Watch all 10 sample video ads made by NextSoft Digital — food, real estate, fashion, tech, education and more. Tap any video to play it.",
             BASE + "/portfolio.html")
        + header("portfolio.html")
        + f"""<section class="section"><div class="wrap">
<div class="section-head"><span class="eyebrow">Our Work</span>
<h1>Sample Video Ads</h1>
<p class="lead">Ten sample ads across eight industries — tap any video to watch it right here. More sample ads are added regularly.</p></div>
<div class="sample-note"><strong>Please note:</strong> every video and poster below is a sample ad produced by NextSoft Digital to demonstrate our work. These are not client projects, and no results are claimed for them.</div>
<div class="filters" role="group" aria-label="Filter work by industry">{filters}</div>
<div class="work-grid">{cards}
{posters}</div>
</div></section>
"""
        + cta_banner()
        + footer()
    )


def page_about():
    return (
        head("about.html", "About NextSoft Digital — Tariq Mahmood, Founder",
             "NextSoft Digital is a digital agency founded by Tariq Mahmood in Pakistan, serving clients worldwide, creating AI video ads, reels and websites that bring customers to your WhatsApp.",
             BASE + "/about.html")
        + header("about.html")
        + f"""<section class="section"><div class="wrap"><div class="about-grid">
<div class="founder-card reveal">
<picture><source srcset="/assets/img/founder.webp" type="image/webp"><img src="/assets/img/founder.webp" alt="Tariq Mahmood, founder of NextSoft Digital, in his office" width="800" height="1000"></picture>
<div class="founder-info"><h3>Tariq Mahmood</h3><p class="role">Founder, NextSoft Digital</p>
<p>“I started NextSoft Digital so small businesses everywhere could advertise like big brands — without big-brand budgets.”</p></div></div>
<div>
<span class="eyebrow">About Us</span>
<h1>A Small Agency with a Simple Mission</h1>
<p class="lead">Help businesses get noticed — and get customers, in Pakistan and worldwide.</p>
<p>NextSoft Digital is a digital agency based in Pakistan, serving clients worldwide. We combine AI video production, professional editing and honest marketing to create ads that a shop owner can afford — and a customer cannot ignore.</p>
<p>We work with restaurants, property dealers, fashion and perfume brands, mobile shops, clinics, gyms, schools and small businesses of every kind. Whether it is one video ad or a full online presence, the goal is always the same: more enquiries, more customers, more growth.</p>
<ul class="check-list">
<li>{CHECK_SVG}<span><strong>No fake promises.</strong> We show you real samples of our work before you pay anything.</span></li>
<li>{CHECK_SVG}<span><strong>Clear quotes first.</strong> You always know the price before the work starts.</span></li>
<li>{CHECK_SVG}<span><strong>Built for growing businesses.</strong> Urdu and English captions, local and international audiences, WhatsApp-first contact.</span></li>
<li>{CHECK_SVG}<span><strong>One team, end to end.</strong> Script, visuals, voiceover, editing and delivery — handled by us.</span></li>
</ul>
<div class="hero-actions"><a class="btn btn-primary" href="portfolio.html">See Our Work</a>
<a class="btn btn-whatsapp" href="{wa_link('Hello NextSoft Digital! I want to work with you.')}">{WA_SVG}Work With Us</a></div>
</div></div></div></section>
<section class="section section-soft"><div class="wrap">
<div class="section-head center"><span class="eyebrow">How It Works</span>
<h2>From Brief to Launch in Four Steps</h2></div>
<div class="process">
<div class="step reveal"><div class="step-num">01</div><h3>Share Your Brief</h3><p>Tell us about your business, your product and the customers you want.</p></div>
<div class="step reveal"><div class="step-num">02</div><h3>We Create a Sample</h3><p>We script, design and produce your video ad or website, matched to your brand.</p></div>
<div class="step reveal"><div class="step-num">03</div><h3>Review &amp; Revise</h3><p>You watch the result and ask for changes until it feels right.</p></div>
<div class="step reveal"><div class="step-num">04</div><h3>Launch &amp; Grow</h3><p>You receive the final files, ready to post with captions and hashtags.</p></div>
</div></div></section>
"""
        + cta_banner()
        + footer()
    )


def page_packages():
    def tier(name, price, blurb, feats, featured=False, tag=""):
        wa = "https://wa.me/923453302216?text=" + urllib.parse.quote(
            f"Assalamualaikum! Mujhe {name} package ki detail chahiye. Mera business: ")
        return f"""<article class="card tier{' featured' if featured else ''} reveal">
{('<span class="tier-tag">' + tag + '</span>') if tag else ''}
<h3>{name}</h3>
<p class="tier-price">{price}</p>
<p>{blurb}</p>
<ul>{''.join('<li>' + CHECK_SVG + '<span>' + f + '</span></li>' for f in feats)}</ul>
<a class="btn {'btn-primary' if featured else 'btn-outline'}" href="{wa}" target="_blank" rel="noopener">Order on WhatsApp</a></article>"""
    return (
        head("packages.html", "Packages & Pricing — NextSoft Digital",
             "Clear, honest USD pricing from NextSoft Digital: AI video ads from $49, monthly packs from $149, websites from $299 and POS software from $399. 48–72 hour delivery, worldwide.",
             BASE + "/packages.html")
        + header("packages.html")
        + f"""<section class="section"><div class="wrap">
<div class="section-head center"><span class="eyebrow">Packages &amp; Pricing</span>
<h1>Simple Packages, Honest Prices</h1>
<p class="lead">Clear prices for businesses in Pakistan and worldwide — no hidden costs. Pick a package, message us on WhatsApp, and we start with a concept for your first ad.</p></div>
<div class="grid-3">
{tier("Starter", "$49 <small>/ ad</small>",
"One polished AI video ad to test what video can do for your business.",
["1 AI video ad (15–30 seconds)", "Professional voiceover", "Captions on every scene (Urdu or English)", "Cover thumbnail included", "WhatsApp call to action", "1 revision included", "Ready for Facebook, Instagram &amp; TikTok"])}
{tier("Growth", "$149 <small>/ month</small>",
"A month of ads that keeps your business in front of customers.",
["4 AI video ads per month", "Professional voiceover &amp; captions", "Cover thumbnails included", "Captions &amp; hashtags for every post", "WhatsApp call to action on every ad", "2 revisions per ad", "Under $38 per ad — save vs Starter"], featured=True, tag="Most Popular")}
{tier("Pro", "$279 <small>/ month</small>",
"Maximum presence for businesses ready to grow fast.",
["8 AI video ads per month", "Everything in Growth, plus", "Posting guidance for every ad", "Priority delivery", "WhatsApp call to action on every ad", "2 revisions per ad"])}
</div>
<p class="price-note">All prices in USD. Delivery in 48–72 hours per ad. 50% advance to start, balance on delivery. Pakistani clients may pay the PKR equivalent at the day's exchange rate. Need something custom? Message us on WhatsApp for a free, fixed quote.</p>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head center"><span class="eyebrow">Websites &amp; Software</span>
<h2>Starting Prices</h2>
<p class="lead">Professional websites and business software, built for customers — final quote depends on pages and features.</p></div>
<div class="grid-3">
<article class="card tier reveal"><h3>Business Website</h3><p class="tier-price">$299 <small>from</small></p><p>A fast, professional website (5–7 pages) with your services, portfolio and a WhatsApp contact button.</p><a class="btn btn-outline" href="contact.html?service=website-development">Get a Quote</a></article>
<article class="card tier reveal"><h3>E-commerce Store</h3><p class="tier-price">$499 <small>from</small></p><p>A complete online store with products, cart and checkout — ready to take orders.</p><a class="btn btn-outline" href="contact.html?service=ecommerce-websites">Get a Quote</a></article>
<article class="card tier reveal"><h3>Shop POS Software</h3><p class="tier-price">$399 <small>from</small></p><p>Billing, stock and reports for your shop — simple software your staff can learn in a day.</p><a class="btn btn-outline" href="contact.html?service=shop-management-software">Get a Quote</a></article>
</div>
</div></section>
"""
        + cta_banner()
        + footer()
    )


def page_faq():
    faqs = [
        ("How much does a video ad cost?",
         "Our prices are clear and fixed, in USD: a single AI video ad (Starter) is $49. Monthly packs: Growth (4 ads) $149/month, and Pro (8 ads) $279/month. Websites start at $299 and POS software at $399. See the Packages page for full details — and message us on WhatsApp if you need something custom."),
        ("How long does it take to make my ad?",
         "Delivery is 48–72 hours per ad, from your brief and advance payment to the final video. We confirm the timeline with you before we start, so you always know when to expect it."),
        ("Can I see a sample for my business before I pay?",
         "Yes. You can watch 10 sample ads on our Work page to judge the quality. For your own business, we discuss the concept and show you the direction before the final work is delivered."),
        ("What do you need from me to start?",
         "Just three things: what you sell, who your customers are, and any photos, logo or offers you want in the ad. Everything else — script, visuals, voiceover and editing — is handled by us."),
        ("Do you also make websites?",
         "Yes. We build fast, mobile-friendly business websites and online stores, with a WhatsApp button and contact form included. See the Website Development service or the Complete package."),
        ("How do I pay?",
         "Payment details are shared on WhatsApp once your quote is agreed. We never ask for payment details through this website's form."),
        ("How will I receive my video?",
         "You receive the final MP4 file directly on WhatsApp, ready to post on Facebook, Instagram and TikTok — with a cover thumbnail, captions and hashtags included."),
        ("Will you post the videos on my pages for me?",
         "No — you post them yourself, so your accounts stay in your control. We deliver everything ready to post, including the caption text and hashtags."),
        ("How does the contact form work?",
         "Right now the form opens WhatsApp with your message already written — press send and we reply there. If you prefer email, write to nextsoftdigital@gmail.com. A direct email form can be connected on request."),
        ("Which businesses do you work with?",
         "Restaurants, property dealers, fashion and perfume brands, mobile and electronics shops, clinics, gyms, salons, schools, grocery stores, e-commerce stores and small businesses of every kind, in Pakistan and worldwide."),
    ]
    items = ""
    for q, a in faqs:
        items += f"""<div class="faq-item reveal"><h3 style="margin:0"><button type="button" class="faq-q" aria-expanded="false"><span>{q}</span><svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button></h3><div class="faq-a" hidden><p>{a}</p></div></div>"""
    return (
        head("faq.html", "Frequently Asked Questions — NextSoft Digital",
             "Answers about NextSoft Digital: video ad prices, turnaround time, samples, websites, payment and delivery. Ask anything else on WhatsApp.",
             BASE + "/faq.html")
        + header("faq.html")
        + f"""<section class="section"><div class="wrap">
<div class="section-head center"><span class="eyebrow">FAQ</span>
<h1>Frequently Asked Questions</h1>
<p class="lead">Everything business owners usually ask us. Anything else? Message us on WhatsApp.</p></div>
<div class="faq-list">{items}</div>
</div></section>
"""
        + cta_banner()
        + footer()
    )


def page_contact():
    options = "".join(
        f'<option value="{slug}">{name}</option>' for slug, name, _ in SERVICES
    )
    return (
        head("contact.html", "Contact Us — NextSoft Digital",
             "Contact NextSoft Digital on WhatsApp +92 345 3302216 or email nextsoftdigital@gmail.com. Tell us about your business and get a free quote for your video ad or website.",
             BASE + "/contact.html")
        + header("contact.html")
        + f"""<section class="section"><div class="wrap">
<div class="section-head"><span class="eyebrow">Contact Us</span>
<h1>Let's Discuss Your Business Goals</h1>
<p class="lead">Tell us about your business and what you want to promote. We usually reply the same day on WhatsApp.</p></div>
<div class="contact-grid">
<div class="form-card reveal">
<!-- TO CONNECT EMAIL DELIVERY: create a free form at formspree.io, then replace
     PLACEHOLDER below with your real form ID, e.g. action="https://formspree.io/f/xabc1234".
     Until then the form sends the enquiry through WhatsApp, which works today. -->
<form id="quote-form" action="https://formspree.io/f/PLACEHOLDER" method="POST">
<div class="form-status" id="form-status" role="status" aria-live="polite"></div>
<a id="form-status-link" href="{WA}" target="_blank" rel="noopener" hidden>Open WhatsApp</a>
<div class="form-row">
<div class="field"><label for="f-name">Your Name *</label>
<input id="f-name" name="name" type="text" autocomplete="name" required placeholder="e.g. Ahmed Khan"></div>
<div class="field"><label for="f-phone">WhatsApp Number *</label>
<input id="f-phone" name="phone" type="tel" autocomplete="tel" required placeholder="e.g. 0300 1234567"></div>
</div>
<div class="field"><label for="f-business">Business Type</label>
<input id="f-business" name="business" type="text" autocomplete="organization" placeholder="e.g. Restaurant in Lahore"></div>
<div class="field"><label for="f-service">Service Needed</label>
<select id="service" name="service">{options}<option value="Other / Not sure yet">Other / Not sure yet</option></select></div>
<div class="field"><label for="f-message">Your Message *</label>
<textarea id="f-message" name="message" required placeholder="Tell us what you want to promote and what you need…"></textarea>
<p class="hint">Write in English or Urdu — whichever is easier for you.</p></div>
<p class="privacy-note">Your details are sent through WhatsApp so we can reply to you directly. We never share your information with anyone else.</p>
<button class="btn btn-whatsapp" type="submit" style="width:100%">{WA_SVG}Send via WhatsApp</button>
</form></div>
<div class="contact-info">
<div class="info-card reveal"><div class="icon-tile">{WA_SVG}</div>
<div><h3>WhatsApp — Fastest Reply</h3><p><a href="{wa_link('Hello NextSoft Digital!')}">{WA_DISPLAY}</a><br>Tap to chat — share your business details and get a quote.</p></div></div>
<div class="info-card reveal"><div class="icon-tile">{MAIL_SVG}</div>
<div><h3>Email</h3><p><a href="mailto:{GMAIL}">{GMAIL}</a><br>For formal enquiries, proposals and longer briefs.</p></div></div>
<div class="info-card reveal"><div class="icon-tile">{FB_SVG}</div>
<div><h3>Facebook</h3><p><a href="{FB}" target="_blank" rel="noopener">NextSoft Digital on Facebook</a><br>Follow our page for sample ads, offers and updates.</p></div></div>
<div class="info-card reveal"><div class="icon-tile">{IG_SVG}</div>
<div><h3>Instagram</h3><p><a href="{IG}" target="_blank" rel="noopener">@nextsoftdigital on Instagram</a><br>Watch our latest reels and sample ads every evening.</p></div></div>
<div class="info-card reveal"><div class="icon-tile">{ICONS['web']}</div>
<div><h3>Where We Work</h3><p>Pakistan &amp; worldwide — we serve businesses everywhere, fully online. All meetings happen on WhatsApp, phone or email.</p></div></div>
<div class="info-card reveal"><div class="icon-tile">{CHECK_SVG}</div>
<div><h3>What Happens Next</h3><p>We reply with questions about your business, then a clear quote and a plan. No payment is taken before you approve the quote.</p></div></div>
</div></div></div></section>
"""
        + footer()
    )


PAGES = {
    "index.html": page_home,
    "services.html": page_services,
    "portfolio.html": page_portfolio,
    "about.html": page_about,
    "packages.html": page_packages,
    "faq.html": page_faq,
    "contact.html": page_contact,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        write(name, fn())
    # sitemap + robots + headers
    urls = "\n".join(
        f'  <url><loc>{BASE}/{"" if n == "index.html" else n}</loc></url>' for n in PAGES
    )
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n")
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n")
    write("_headers", """/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.css\n  Cache-Control: public, max-age=86400\n/*.js\n  Cache-Control: public, max-age=86400\n/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Content-Security-Policy: default-src 'self'; img-src 'self' data:; media-src 'self'; font-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self' https://formspree.io; frame-ancestors 'none'; base-uri 'self'; form-action 'self' https://formspree.io https://wa.me\n""")
    print("done.")
