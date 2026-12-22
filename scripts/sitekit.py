#!/usr/bin/env python3
"""Shared design system and the static pages of roysoldquick.com.

Every page on the site (homepage, seller pages, city pages, about, listings,
home search, and the Market Updates pages built by build.py) uses the same
head, header, contact section, footer and call card from this file, so the
whole site stays consistent. Standard library only.

    python3 scripts/sitekit.py      # rebuild the static pages
    python3 scripts/build.py     # rebuild the blog (and calls sitekit.py first)
"""
import datetime as dt
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://roysoldquick.com"
esc = html.escape

ROY = {
    "name": "Roy Quick",
    "phone": "980-416-6412",
    "tel": "+19804166412",
    "email": "roy@roysoldquick.com",
    "dre": "02417080",
    "street": "222 Avenida Del Mar",
    "city": "San Clemente",
    "zip": "92672",
}

# Every public profile, in the same order everywhere (schema sameAs, footer, about page).
PROFILES = [
    ("Google", "https://www.google.com/maps?cid=12385151645661808163"),
    ("Instagram", "https://www.instagram.com/roysoldquick/"),
    ("YouTube", "https://www.youtube.com/@roysoldquick"),
    ("Facebook", "https://www.facebook.com/profile.php?id=61581441453609"),
    ("LinkedIn", "https://www.linkedin.com/in/roy-quick-9703b62b9/"),
    ("Zillow", "https://www.zillow.com/profile/RoyQuickOCRealtor"),
    ("Realtor.com", "https://www.realtor.com/realestateagents/69e0f2f60afc539e8a981143"),
    ("Homes.com", "https://www.homes.com/real-estate-agents/roy-quick/mq3v1xh/"),
    ("Yelp", "https://www.yelp.com/biz/roy-quick-luxre-realty-san-clemente"),
    ("Nextdoor", "https://nextdoor.com/page/roy-quick-realtor-luxre-realty-san-clemente-ca/"),
]
SAME_AS = [u for _, u in PROFILES]
GOOGLE_REVIEWS = PROFILES[0][1]

UNSPLASH = "https://images.unsplash.com/"


def ux(photo, w=1600):
    return f"{UNSPLASH}{photo}?auto=format&fit=crop&w={w}&q=75"


# ---------------------------------------------------------------------------
# The seven cities. Copy is written per city so no two pages read the same.
# ---------------------------------------------------------------------------
CITIES = [
    {
        "slug": "san-clemente", "name": "San Clemente", "zips": "92672, 92673 and 92674",
        "photo": ("photo-1519050959391-ce49bd1a6058", "Aerial view of the San Clemente Pier with hillside homes rising behind the beach", "Jessi Pena", "https://unsplash.com/photos/2amYDWl_rIc"),
        "tag": "My hometown, and where my office is.",
        "intro": "San Clemente is home. My office is on Avenida Del Mar, I walk the pier, and I know how different selling a Pier Bowl cottage is from selling a Talega two-story. Buyers here are paying for a lifestyle, so your home needs to be priced and presented for exactly the buyer who wants your part of town.",
        "hoods": ["Pier Bowl", "Southwest San Clemente", "North Beach", "Talega", "Forster Ranch", "Rancho San Clemente", "Marblehead", "Shorecliffs", "Cyprus Shore", "Sea Summit"],
        "angle": [
            ("Price for your pocket of town", "Ocean views, walk-to-beach streets and newer inland communities all sell differently. I price from the closest true comparables, not a city-wide average."),
            ("Show the lifestyle", "Professional photos, video and social reach that sell the morning surf, the Del Mar coffee walk and the sunsets, not just square footage."),
            ("Know the paperwork", "HOAs, Mello-Roos in newer communities and coastal-zone details come up here. I get them organized before buyers ask, so escrow stays calm."),
        ],
    },
    {
        "slug": "dana-point", "name": "Dana Point", "zips": "92624 and 92629",
        "photo": ("photo-1718145542654-d48bfc8fc05e", "Dana Point Harbor from the bluffs, with Baby Beach and rows of docked boats", "Chelsea Audibert", "https://unsplash.com/photos/UfaLjH2Ch4c"),
        "tag": "Harbor town, bluff-top views, Capo Beach charm.",
        "intro": "Dana Point buyers come for the harbor, the headlands and the views, and they compare carefully. From Monarch Beach to Capistrano Beach, the right list price and a story about how your home lives day to day are what bring the strongest offers.",
        "hoods": ["Monarch Beach", "Capistrano Beach", "Lantern District", "Dana Point Harbor", "Niguel Shores", "Monarch Bay Plaza area", "Palisades", "Dana Point Bluffs"],
        "angle": [
            ("Views, valued correctly", "A partial ocean view and a whitewater view are worth very different money. I study recent view sales street by street before we choose a price."),
            ("Second-home buyers, reached", "Many Dana Point buyers live elsewhere. Your home gets marketed to them online and through LUXRE's network, not just to the neighborhood."),
            ("Gated and HOA details handled", "Guard-gated communities and HOAs mean extra documents and rules. I gather them early so nothing slows your sale."),
        ],
    },
    {
        "slug": "san-juan-capistrano", "name": "San Juan Capistrano", "zips": "92675",
        "photo": None,
        "tag": "Mission town character, horse properties and quiet streets.",
        "intro": "San Juan Capistrano is one of the most varied markets in South County: historic homes near the Mission and Los Rios, equestrian properties, hillside estates and newer communities next door in Rancho Mission Viejo. Each one draws a different buyer, so a one-size-fits-all listing leaves money on the table.",
        "hoods": ["Los Rios Historic District", "Mission area", "San Juan Hills", "Capistrano Valley", "Hidden Mountain", "Marbella", "Rancho Mission Viejo nearby"],
        "angle": [
            ("The right buyer for your property type", "Equestrian, historic, golf-course or family homes each have their own buyer pool. I market straight to the buyers who want what you have."),
            ("Land and zoning questions answered", "Larger lots and horse-keeping rules invite questions. I have the answers ready so buyers stay confident."),
            ("Presentation that fits", "Character homes need photos and copy that show their story. I invest in that up front."),
        ],
    },
    {
        "slug": "mission-viejo", "name": "Mission Viejo", "zips": "92691 and 92692",
        "photo": None,
        "tag": "Lake living, great schools, steady demand.",
        "intro": "Mission Viejo is a family market. Buyers here care about schools, the lake, parks and commute, and they move quickly when a home is priced right and shows well. My job is to make your home the obvious choice the weekend it goes live.",
        "hoods": ["Lake Mission Viejo", "Pacific Hills", "Casta del Sol", "Aegean Hills", "Mission Viejo Country Club area", "Linda Vista", "Madrid del Lago", "Palmia"],
        "angle": [
            ("Launch weekend strategy", "Prep, pricing and marketing timed so your home gets the most buyers through the door in its first days on the market."),
            ("Lake and HOA value shown clearly", "Lake membership, HOA amenities and age-qualified communities like Casta del Sol and Palmia get explained up front, so buyers understand the value."),
            ("Smart, budget-friendly prep", "I'll tell you honestly which fixes pay you back and which to skip."),
        ],
    },
    {
        "slug": "laguna-niguel", "name": "Laguna Niguel", "zips": "92677",
        "photo": None,
        "tag": "Ocean breezes, hillside views, master-planned calm.",
        "intro": "Laguna Niguel buyers want space, views and a quiet neighborhood close to the coast. With so many master-planned communities and HOAs, small differences in view, lot and upgrades make a big difference in price. I help you show off exactly what sets your home apart.",
        "hoods": ["Bear Brand Ranch", "Ocean Ridge", "Rancho Niguel", "Beacon Hill", "Marina Hills", "Kite Hill", "Niguel Summit", "Laguna Niguel Regional Park area"],
        "angle": [
            ("Compare like with like", "I price against homes with the same view, lot and HOA profile, so your list price holds up to buyers and appraisers."),
            ("Highlight upgrades buyers pay for", "Kitchens, outdoor living and views get shown in a way that justifies your price."),
            ("Guard-gated expertise", "Bear Brand, Ocean Ridge and other gated communities have their own process for showings. I run it smoothly."),
        ],
    },
    {
        "slug": "irvine", "name": "Irvine", "zips": "92602, 92603, 92604, 92606, 92612, 92614, 92618 and 92620",
        "photo": None,
        "tag": "Villages, top schools and buyers from around the world.",
        "intro": "Irvine is a data-driven market. Buyers compare villages, schools, HOA dues and Mello-Roos line by line, and many are relocating from other states or countries. A clear pricing story and polished, detailed marketing are how your home stands out.",
        "hoods": ["Turtle Rock", "Woodbridge", "Northwood", "Quail Hill", "Portola Springs", "Great Park Neighborhoods", "Orchard Hills", "Shady Canyon", "University Park", "Westpark"],
        "angle": [
            ("Pricing with the numbers shown", "I put together a clear comparison of your village, school boundaries and monthly costs, so buyers see the value at a glance."),
            ("Reach beyond Orange County", "Irvine buyers come from everywhere. Your listing gets syndicated widely, including LUXRE's international exposure."),
            ("Mello-Roos and HOA ready", "Special-tax and HOA details are gathered up front so buyers and lenders aren't surprised in escrow."),
        ],
    },
    {
        "slug": "orange", "name": "Orange", "zips": "92865 to 92869",
        "photo": None,
        "tag": "Old Towne charm, view homes and big lots.",
        "intro": "The City of Orange is where I represented buyers on a single-story home on East Burton Avenue in November 2026, and it's a city I know well. From Old Towne's historic bungalows to Orange Park Acres horse properties and the view homes in the hills, the right buyer for your home is out there, and I'll find them.",
        "hoods": ["Old Towne Orange Historic District", "Orange Park Acres", "Orange Hills", "Serrano Heights", "Santiago Hills", "El Modena", "Olive", "Orange Olive Road corridor"],
        "angle": [
            ("Historic district know-how", "Old Towne homes come with design standards that buyers ask about. I explain them up front so they become a selling point."),
            ("Lots and land, valued properly", "Bigger lots, ADU potential and horse-keeping property need careful pricing. I do the homework before we list."),
            ("Local proof", "I'm actively listing and closing in Orange, so I know what buyers here are paying for right now."),
        ],
    },
]
CITY_NAMES = [c["name"] for c in CITIES]

# Listings shown on the homepage and the listings page.
LISTINGS = [
    {
        "status": "For sale", "city": "Orange", "addr": "2117 N Orange Olive Rd, Orange, CA 92865",
        "price": "$2,900,000", "type": "Commercial · land, building and business",
        "facts": [("±0.52", "Acre lot"), ("C-1", "Zoning"), ("2,109", "Bldg sq ft")],
        "blurb": "Own the land, the building and the long-established Lighthouse Laundromat with all equipment. A 22,605 sq ft C-1 lot on high-traffic Orange Olive Rd with wide frontage, a pylon sign and a seller-reported drive-through entitlement (buyer to verify with the City).",
        "mls": "MLS# OC26225226 · OC26225221",
    },
    {
        "status": "In escrow", "city": "San Jacinto", "addr": "772 Saint Alban Rd, San Jacinto, CA 92583",
        "price": "$309,999", "type": "Single-story · gated 55+ community",
        "facts": [("2", "Beds"), ("2", "Baths"), ("1,503", "Sq ft")],
        "blurb": "Single-story home in Maravilla Estates, a gated 55+ community. Open floor plan, updated baths, indoor laundry, solar and a 2-car attached garage. In escrow, and the seller is open to backup offers.",
        "mls": "MLS# OC26215204",
    },
    {
        "status": "In escrow", "city": "Los Angeles", "addr": "1272 & 1274 W Court St, Los Angeles, CA 90026",
        "price": "$1,100,000", "type": "Land · R4 zoning near Downtown LA · list price for 1272",
        "facts": [("2", "Lots in escrow"), ("R4", "Zoning")],
        "blurb": "Two adjacent high-density R4 lots just west of Downtown LA, now in escrow together. Selling land or a teardown? Ask me how I marketed these.",
        "mls": "MLS# OC26160130",
    },
]
SOLD = [
    {
        "status": "Sold · Nov 2026", "city": "Orange", "addr": "811 E Burton Ave, Orange, CA 92865",
        "price": "$1,000,000", "type": "Represented the buyers",
        "facts": [("4", "Beds"), ("2", "Baths"), ("2,159", "Sq ft")],
        "blurb": "A single-story 4-bedroom home in Orange, closed in November 2026. Thinking about selling nearby? I know exactly what buyers paid here and why.",
        "mls": "MLS# OC26237071",
    },
]

# Reels from instagram.com/roysoldquick, embedded with Instagram's own player.
REELS = [
    ("Dgq7TegSHEJ", "Touring a home under $3M"),
    ("DczsLIKS_v_", "New construction in San Clemente"),
    ("DeDVW3mya23", "A $1.2M San Clemente fixer with ocean views"),
    ("DaCCgs-SZC5", "Listing photo day with LUXRE"),
    ("DdDQclAS4MN", "You live where people vacation"),
    ("DZ86kWAS5g1", "Nick's, San Clemente"),
    ("Db4jR5bKe-g", "Point Break Burger Co."),
]

LUXRE_STATS = [("$2B+", "Total sales volume"), ("14", "Years in real estate"), ("2", "Offices, San Clemente & Huntington Beach"), ("3", "Counties: LA, Orange & San Diego")]
LUXRE_NOTE = "Brokerage-wide figures for LUXRE Realty, Inc., as published at luxrerealty.com (December 2026). They describe the brokerage Roy is part of, not Roy's individual sales."


# ---------------------------------------------------------------------------
# Shared chunks
# ---------------------------------------------------------------------------
FONTS_LINKS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
               '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
               '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@200;300;400;500;600&family=Cormorant+Garamond:ital,wght@1,400;1,500&display=swap">\n'
               '<link rel="stylesheet" href="/assets/site.css?v=20261208d">\n'
               '<link rel="icon" type="image/png" href="/logo-dark.png">\n'
               '<link rel="alternate" type="application/rss+xml" title="Roy Quick Market Updates" href="/feed.xml">')


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + "</script>"


def agent_ld():
    return {
        "@type": "RealEstateAgent",
        "@id": f"{SITE}/#roy",
        "name": "Roy Quick, Realtor® – LUXRE Realty",
        "alternateName": ["Roy Quick", "Roy Quick Real Estate", "Roy Sold Quick"],
        "slogan": "Listed right. Sold Quick.",
        "description": "Roy Quick is an Orange County Realtor® and listing agent with LUXRE Realty who helps homeowners sell their homes in San Clemente, Dana Point, San Juan Capistrano, Mission Viejo, Laguna Niguel, Irvine and Orange, including homes that didn't sell the first time. Every listing is marketed with Zillow Showcase.",
        "url": f"{SITE}/",
        "image": f"{SITE}/roy.jpg",
        "logo": f"{SITE}/logo-dark.png",
        "telephone": "+1-980-416-6412",
        "email": ROY["email"],
        "priceRange": "$$$",
        "address": {"@type": "PostalAddress", "streetAddress": ROY["street"], "addressLocality": ROY["city"],
                    "addressRegion": "CA", "postalCode": ROY["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 33.4270, "longitude": -117.6120},
        "areaServed": [{"@type": "City", "name": f"{c}, CA"} for c in CITY_NAMES] +
                      [{"@type": "AdministrativeArea", "name": "Orange County, CA"}],
        "knowsAbout": ["Selling a home", "Listing a home for sale", "Home valuation", "Pricing strategy",
                       "Relisting expired and cancelled listings", "Real estate marketing", "Zillow Showcase listings",
                       "Orange County housing market"] + [f"{c} real estate" for c in CITY_NAMES],
        "parentOrganization": {"@type": "RealEstateAgent", "name": "LUXRE Realty, Inc.", "url": "https://luxrerealty.com/"},
        "sameAs": SAME_AS,
    }


def person_ld():
    return {
        "@type": "Person",
        "@id": f"{SITE}/#person",
        "name": "Roy Quick",
        "jobTitle": "Realtor® and listing agent",
        "url": f"{SITE}/about/",
        "image": f"{SITE}/roy.jpg",
        "worksFor": {"@type": "RealEstateAgent", "name": "LUXRE Realty, Inc.", "url": "https://luxrerealty.com/"},
        "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                          "name": f"California DRE Salesperson License #{ROY['dre']}"},
        "memberOf": [{"@type": "Organization", "name": "National Association of REALTORS®"},
                     {"@type": "Organization", "name": "California Regional MLS (CRMLS)"}],
        "knowsAbout": ["Selling a home in Orange County", "Home pricing strategy", "Relisting homes that didn't sell"],
        "sameAs": SAME_AS,
    }


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def head(title, desc, path, og_image=None, extra_graph=None, og_type="website", extra_head=""):
    url = SITE + path
    og = og_image or f"{SITE}/roy.jpg"
    graph = [agent_ld(), person_ld()] + (extra_graph or [])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Roy Quick">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Roy Quick Real Estate">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{esc(og)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(og)}">
<meta name="geo.region" content="US-CA">
<meta name="geo.placename" content="San Clemente">
{FONTS_LINKS}
{extra_head}{ld({"@context": "https://schema.org", "@graph": graph})}
</head>"""


def header(current=""):
    def cur(key):
        return ' aria-current="page"' if key == current else ""
    cities = "\n".join(f'          <li><a href="/sell/{c["slug"]}/"{cur(c["slug"])}>{c["name"]}</a></li>' for c in CITIES)
    return f"""<a class="skip" href="#main">Skip to main content</a>
<header class="site">
  <div class="bar">
    <a class="brand" href="/" aria-label="Roy Quick Real Estate, home"><img src="/logo-light.png" alt="Roy Quick Real Estate" width="48" height="45"><span>Roy Quick<small>Realtor® · LUXRE Realty</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="sr">Menu</span></button>
    <nav id="menu" aria-label="Main">
      <ul class="top">
        <li class="dd"><button type="button" aria-expanded="false">Sell</button>
          <div class="panel">
            <ul class="col">
              <li class="lbl">Sell with Roy</li>
              <li><a href="/home-value/"{cur("home-value")}>What's my home worth?</a></li>
              <li><a href="/didnt-sell/"{cur("didnt-sell")}>Didn't sell the first time?</a></li>
              <li><a href="/#process">How I sell your home</a></li>
            </ul>
            <ul class="col">
              <li class="lbl">Selling in</li>
{cities}
            </ul>
          </div>
        </li>
        <li class="dd"><button type="button" aria-expanded="false">Buy</button>
          <div class="panel narrow">
            <ul class="col">
              <li><a href="/home-search/"{cur("home-search")}>Home search</a></li>
              <li><a href="/listings/"{cur("listings")}>My listings</a></li>
            </ul>
          </div>
        </li>
        <li><a href="/market-updates/"{cur("market-updates")}>Market updates</a></li>
        <li><a href="/about/"{cur("about")}>About</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
      <a class="luxre-logo" href="https://luxrerealty.com/" target="_blank" rel="noopener" aria-label="LUXRE Realty"><img src="/assets/luxre-logo-light.png" alt="LUXRE Realty" width="120" height="62"></a>
    </nav>
  </div>
</header>"""


def contact_section(heading="Let's talk about your home.", sub=None, source="Website - Contact", default="Sell"):
    sub = sub or "Tell me a little about your home and what you're hoping for. I answer every message myself, usually the same day."
    opts = ["Sell", "Get a home value", "My home didn't sell", "Buy", "Something else"]
    options = "".join(f'<option{" selected" if o == default else ""}>{o}</option>' for o in opts)
    return f"""<section class="contact" id="contact">
  <div class="wrap grid">
    <div class="copy">
      <p class="eyebrow">Contact</p>
      <h2>{esc(heading)}</h2>
      <p class="lede">{esc(sub)}</p>
      <dl>
        <div><dt>Call or text</dt><dd><a href="tel:{ROY['tel']}">{ROY['phone']}</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{ROY['email']}">{ROY['email']}</a></dd></div>
        <div><dt>Office</dt><dd>{ROY['street']}<br>{ROY['city']}, CA {ROY['zip']}</dd></div>
      </dl>
    </div>
    {lead_form("c", source, options)}
  </div>
</section>"""


def lead_form(pid, source, options, address_label="Property address", address_required=False, button="Send to Roy", extra=""):
    req = " required" if address_required else ""
    opt = "" if address_required else ' <span class="opt">(optional)</span>'
    return f"""<form class="lead-form" data-lead data-source="{esc(source)}" novalidate>
      <div class="f"><label for="{pid}-name">Name</label><input id="{pid}-name" name="name" autocomplete="name" required></div>
      <div class="f"><label for="{pid}-phone">Phone</label><input id="{pid}-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="f full"><label for="{pid}-email">Email</label><input id="{pid}-email" name="email" type="email" autocomplete="email"></div>
      <div class="f full"><label for="{pid}-address">{address_label}{opt}</label><input id="{pid}-address" name="address" autocomplete="street-address"{req}></div>
      {f'<div class="f full"><label for="{pid}-type">I&rsquo;m looking to</label><select id="{pid}-type" name="looking_to">{options}</select></div>' if options else ''}
      {extra}
      <div class="f full"><label for="{pid}-msg">Anything I should know? <span class="opt">(optional)</span></label><textarea id="{pid}-msg" name="message"></textarea></div>
      <div class="f full"><label class="check" for="{pid}-sms"><input type="checkbox" id="{pid}-sms" name="sms_consent" value="yes"> <span>Yes, Roy Quick may text me about my real estate needs at the number above. Message frequency varies. Message and data rates may apply. Reply STOP to opt out or HELP for help. Consent is not required to work with me.</span></label></div>
      <div class="hp" aria-hidden="true"><label for="{pid}-website">Leave this empty</label><input id="{pid}-website" name="website" tabindex="-1" autocomplete="off"></div>
      <div class="form-foot">
        <button class="btn btn-gold" type="submit">{button}</button>
        <p class="fine">By sending this, you agree that Roy Quick may contact you by phone or email about your request. See the <a href="/privacy.html">Privacy Policy</a>.</p>
        <p class="err" hidden></p>
      </div>
    </form>"""


def footer():
    city_links = " · ".join(f'<a href="/sell/{c["slug"]}/">{c["name"]}</a>' for c in CITIES)
    socials = " · ".join(f'<a href="{u}" target="_blank" rel="noopener me">{n}</a>' for n, u in PROFILES)
    return f"""<footer class="site">
  <div class="wrap">
    <div class="top">
      <div class="brandcol">
        <img src="/logo-light.png" alt="Roy Quick Real Estate" width="86" height="80" loading="lazy">
        <p class="tagline">Listed right. <em>Sold Quick.</em></p>
      </div>
      <div>
        <p class="lbl">Sell</p>
        <p><a href="/home-value/">What's my home worth?</a><br><a href="/didnt-sell/">Didn't sell the first time?</a><br><a href="/listings/">Listings</a><br><a href="/market-updates/">Market updates</a><br><a href="/about/">About Roy</a></p>
      </div>
      <div>
        <p class="lbl">Selling in</p>
        <p class="cities">{city_links}</p>
      </div>
      <div>
        <p class="lbl">Reach me</p>
        <p><a href="tel:{ROY['tel']}">{ROY['phone']}</a><br><a href="mailto:{ROY['email']}">{ROY['email']}</a><br>{ROY['street']}<br>{ROY['city']}, CA {ROY['zip']}</p>
      </div>
    </div>
    <p class="socials">{socials}</p>
    <div class="legal">
      <p><strong>Roy Quick, Realtor®</strong> · CA DRE# {ROY['dre']} · <strong>LUXRE Realty, Inc.</strong> · CA DRE# 01897290</p>
      <p>Roy Quick is a licensed real estate salesperson with LUXRE Realty, Inc., which is responsible for this advertising. Information is deemed reliable but not guaranteed. Home value estimates are not appraisals. Nothing on this site is legal, tax or lending advice. Equal Housing Opportunity.</p>
      <p><a href="/privacy.html">Privacy Policy &amp; Terms</a> · <a href="/privacy.html#accessibility">Accessibility</a> · <a href="/sitemap.xml">Sitemap</a> · © {dt.date.today().year} Roy Quick Real Estate</p>
    </div>
  </div>
</footer>
<aside class="callcard" aria-label="Call or text Roy">
  <button class="cc-close" type="button" aria-label="Hide">×</button>
  <img src="/assets/roy-avatar.jpg" alt="" width="52" height="52">
  <div class="cc-text"><strong>Talk to Roy</strong><span>Usually replies the same day</span></div>
  <div class="cc-btns"><a href="tel:{ROY['tel']}">Call</a><a href="sms:{ROY['tel']}">Text</a></div>
</aside>
<script src="/assets/site.js?v=20261221d" defer></script>"""


def page(title, desc, path, body, current="", og_image=None, graph=None, contact=None, extra_head=""):
    contact_html = contact_section(**contact) if contact is not None else contact_section()
    return f"""{head(title, desc, path, og_image, graph, extra_head=extra_head)}
<body>
{header(current)}
<main id="main">
{body}
{contact_html}
</main>
{footer()}
</body>
</html>
"""


def faq_block(faqs, heading="Questions sellers ask me"):
    items = "\n".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    return f"""<section class="sec faqsec"><div class="wrap two">
  <div><p class="eyebrow">FAQ</p><h2 class="h">{esc(heading)}</h2></div>
  <div class="faq">{items}</div>
</div></section>"""


def faq_ld(faqs):
    import re
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in faqs]}


def listing_card(l, closed=False):
    facts = "".join(f"<div><b>{v}</b>{k}</div>" for v, k in l["facts"])
    mls = f'<span class="mls">{l["mls"]}</span>' if l["mls"] else ""
    ask = esc(l["addr"].split(",")[0] + ", " + l["city"])
    btn = (f'<a class="btn btn-line-dark" href="/home-value/">What\'s my home worth?</a>' if closed else
           f'<button class="btn btn-line-dark" type="button" data-ask="{ask}">Ask about this property</button>')
    return f"""<article class="lcard{' closed' if closed else ''}">
  <div class="ltop"><span class="status">{esc(l['status'])}</span><span class="lcity">{esc(l['city'])}</span></div>
  <h3>{esc(l['addr'])}</h3>
  <p class="ltype">{esc(l['type'])}</p>
  <p class="lprice">{l['price']}</p>
  <div class="lfacts">{facts}</div>
  <p class="lblurb">{esc(l['blurb'])}</p>
  <div class="lfoot">{btn}{mls}</div>
</article>"""


def listings_block(show_head=True):
    active = "\n".join(listing_card(l) for l in LISTINGS)
    sold = "\n".join(listing_card(l, True) for l in SOLD)
    headhtml = """<div class="shead"><p class="eyebrow">Listings &amp; recent sales</p><h2 class="h">For sale and in escrow</h2></div>""" if show_head else ""
    return f"""{headhtml}
<div class="lgrid">{active}</div>
<h3 class="subh">Recently closed</h3>
<div class="lgrid">{sold}</div>"""


def luxre_band():
    stats = "".join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in LUXRE_STATS)
    return f"""<section class="sec dark luxre" id="luxre">
  <div class="wrap">
    <div class="shead center"><p class="eyebrow">Backed by LUXRE Realty</p><h2 class="h">A boutique brokerage with a big reach</h2></div>
    <div class="stats">{stats}</div>
    <p class="note">{LUXRE_NOTE}</p>
    <blockquote class="quote">“We are the light of real estate.”<cite>LUXRE Realty, founded by Debra Gietter</cite></blockquote>
  </div>
</section>"""


SHOWCASE_STATS = [("75%", "More views, saves & shares"), ("2%", "Higher sale price, about $7K on average"), ("14", "Days: more likely to go pending in the first two weeks"), ("<1%", "Of Zillow listings get Showcase")]
SHOWCASE_NOTE = "Figures published by Zillow for Zillow Showcase listings compared with similar, nearby non-Showcase listings on Zillow (zillow.com/sell/showcase and Zillow's Showcase seller facts, 2025 data). They are Zillow's averages, not a guarantee for any one home."


def showcase_band(dark=False):
    stats = "".join(f'<div><b>{v}</b><span>{k}</span></div>' for v, k in SHOWCASE_STATS)
    feats = ["Top placement in Zillow search results", "A Showcase tag on the map and in search",
             "Scrolling high-resolution photo gallery", "Interactive floor plan and virtual tour",
             "Emails sent to buyers whose searches match your home"]
    fl = "".join(f"<li>{f}</li>" for f in feats)
    return f"""<section class="sec {'dark' if dark else 'bone'} showcase" id="zillow-showcase">
  <div class="wrap">
    <div class="shead center"><p class="eyebrow">Included with every listing</p><h2 class="h">Your home on Zillow Showcase</h2>
    <p class="lede center-lede">Most buyers start on Zillow. Every home I list gets Zillow Showcase, Zillow's premium, immersive listing, so your home is the one buyers stop scrolling for.</p></div>
    <div class="stats">{stats}</div>
    <p class="note">{SHOWCASE_NOTE}</p>
    <ul class="feats">{fl}</ul>
  </div>
</section>"""


def reels_block():
    cards = "\n".join(
        f'<a class="reel" href="https://www.instagram.com/reel/{rid}/" target="_blank" rel="noopener"><span class="rimg"><img src="/assets/reels/{rid}.jpg" alt="{esc(t)}, Instagram reel by @roysoldquick" width="540" height="960" loading="lazy"><span class="play" aria-hidden="true"></span></span><span class="rcap">{esc(t)}</span></a>'
        for rid, t in REELS)
    return f"""<section class="sec reels" id="reels">
  <div class="wrap">
    <div class="shead row"><div><p class="eyebrow">On the ground in Orange County</p><h2 class="h">Homes, neighborhoods &amp; the local spots</h2></div>
    <a class="btn btn-line-dark" href="https://www.instagram.com/roysoldquick/" target="_blank" rel="noopener">Follow @roysoldquick</a></div>
    <p class="lede narrowp">Every home I sell gets the same treatment: real video, real reach, and a story about why living there is great. Here's a taste.</p>
    <div class="reelrow">{cards}</div>
  </div>
</section>"""


def cities_block(exclude=None):
    tiles = "\n".join(f'<a class="ctile" href="/sell/{c["slug"]}/"><span>{c["name"]}</span><small>{esc(c["tag"])}</small></a>'
                      for c in CITIES if c["slug"] != exclude)
    if not exclude:
        tiles += '\n<a class="ctile all" href="/home-value/"><span>Anywhere in OC</span><small>Get a free home value for your address →</small></a>'
    else:
        tiles += '\n<a class="ctile all" href="/home-value/"><span>Home value</span><small>What is my home worth? →</small></a>'
    return f"""<section class="sec bone" id="areas">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">Where I sell</p><h2 class="h">{'Selling across Orange County' if not exclude else 'Other cities I sell in'}</h2></div>
    <div class="ctiles">{tiles}</div>
  </div>
</section>"""


PROCESS = [
    ("01", "Price it right", "I study what actually sold near you, what didn't, and why. You get a clear price strategy with the comps behind it, not a number pulled from the air to win your listing."),
    ("02", "Market it like it matters", "Zillow Showcase on every listing, professional photos and video, a property website, social media that reaches thousands of local viewers a month, and LUXRE's syndication to outlets around the world."),
    ("03", "Negotiate and close", "I vet every buyer and their financing, negotiate hard on price and terms, and keep you updated every week until the keys change hands."),
]


def process_block():
    steps = "".join(f'<div class="step"><span class="num">{n}</span><h3>{t}</h3><p>{p}</p></div>' for n, t, p in PROCESS)
    return f"""<section class="sec" id="process">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">How I sell your home</p><h2 class="h">Three steps. No guesswork.</h2></div>
    <div class="steps">{steps}</div>
    <div class="cta-row"><a class="btn btn-dark" href="/home-value/">Get my home value</a><a class="btn btn-line-dark" href="tel:{ROY['tel']}">Call {ROY['phone']}</a></div>
  </div>
</section>"""


def didnt_sell_teaser():
    return """<section class="sec split-dark">
  <div class="wrap two">
    <div><p class="eyebrow">Expired or cancelled?</p><h2 class="h">Didn't sell the first time? It can still sell.</h2></div>
    <div><p class="lede">Most homes come off the market for a reason that can be fixed: price, presentation, exposure or communication. I'll show you exactly what went wrong and the plan to fix it, and you can cancel my listing agreement anytime if I'm not delivering.</p>
    <div class="cta-row"><a class="btn btn-gold" href="/didnt-sell/">See my relist plan</a></div></div>
  </div>
</section>"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def home():
    graph = [{"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "Roy Quick Real Estate",
              "publisher": {"@id": f"{SITE}/#roy"}, "inLanguage": "en-US"},
             {"@type": "WebPage", "@id": f"{SITE}/#home", "url": f"{SITE}/", "name": "Roy Quick | Orange County Realtor® & Listing Agent",
              "about": {"@id": f"{SITE}/#roy"}, "isPartOf": {"@id": f"{SITE}/#site"}}]
    body = f"""<section class="hero">
  <div class="hero-copy">
    <p class="eyebrow">Orange County Realtor® · LUXRE Realty</p>
    <h1>Roy Quick<span class="h1sub">Orange County listing agent</span></h1>
    <p class="tagline">Listed right. <em>Sold Quick.</em></p>
    <p class="lede">I help homeowners in San Clemente, Dana Point and across Orange County sell for the most money with the least stress, even if your home didn't sell the first time.</p>
    <div class="cta-row"><a class="btn btn-gold" href="/home-value/">What's my home worth?</a><a class="btn btn-line" href="#contact">Let's talk</a></div>
    <a class="gbadge" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener"><span class="stars" aria-hidden="true">★★★★★</span> 5.0 on Google · Read my reviews</a>
  </div>
  <div class="hero-img"><img src="/roy.jpg" alt="Roy Quick, Orange County Realtor, at the San Clemente Pier" width="1100" height="1650" fetchpriority="high"></div>
</section>

<section class="sec story" id="story">
  <div class="wrap two">
    <div>
      <p class="eyebrow">My story</p>
      <h2 class="h">Why I do this</h2>
      <p class="sig">Roy Quick</p>
    </div>
    <div class="prose">
      <p class="big">Selling your home is a big deal. It's memories, it's your next chapter, and it's a lot of money on the line.</p>
      <p>Growing up, the people I looked up to were in real estate. I watched how a great agent could change a family's life, and I decided that's who I wanted to be. Today I live in San Clemente, my office is on Avenida Del Mar, and helping homeowners sell is what I do every day.</p>
      <p>I'm in the relationship business. I want you to feel like you have someone in your corner from the first conversation to the day you hand over the keys: a clear pricing plan, marketing that gets real eyes on your home, and communication you can count on, so you're never left wondering what's next.</p>
      <p>And if your home already sat on the market and didn't sell, I love those listings. They need someone willing to work harder and think differently. That's me.</p>
      <div class="cta-row"><a class="btn btn-line-dark" href="/about/">More about me</a></div>
    </div>
  </div>
</section>

{process_block()}

{showcase_band()}

{luxre_band()}

<section class="sec" id="listings">
  <div class="wrap">
{listings_block()}
    <div class="cta-row"><a class="btn btn-line-dark" href="/listings/">All listings</a><a class="btn btn-line-dark" href="https://luxrerealty.com/properties/sale" target="_blank" rel="noopener">LUXRE Realty listings</a></div>
  </div>
</section>

{didnt_sell_teaser()}

{cities_block()}

{reels_block()}

<!-- LATEST_POSTS_START -->
<!-- LATEST_POSTS_END -->
"""
    return page("Roy Quick | Orange County Realtor® & Listing Agent | Listed Right. Sold Quick.",
                "Roy Quick is an Orange County Realtor® with LUXRE Realty helping homeowners sell in San Clemente, Dana Point, San Juan Capistrano, Mission Viejo, Laguna Niguel, Irvine and Orange. Free home value.",
                "/", body, graph=graph,
                extra_head='<link rel="preload" as="image" href="/roy.jpg">\n')


def home_value():
    faqs = [
        ("How accurate is an online home value estimate?",
         "Online estimates are a starting point, but they can't see your upgrades, your view, your lot or the condition of your home, so they're often off by tens of thousands of dollars in Orange County. I look at the homes that actually sold near you and adjust for the details an algorithm misses."),
        ("Is the home value report really free?",
         "Yes. There's no cost and no obligation to list with me. If you decide to sell later, you'll already have a clear number and a plan."),
        ("How fast will I get my number?",
         "Usually within one business day. I'll send a range with the comparable sales behind it and walk you through it by phone if you'd like."),
        ("What affects my home's value the most?",
         "Location and the most recent comparable sales come first, then size, lot, view, condition and upgrades. Timing and how a home is presented also change what buyers will pay, which is why I give you a pricing strategy, not just a number."),
    ]
    graph = [crumbs_ld([("Home", "/"), ("What's my home worth?", "/home-value/")]), faq_ld(faqs),
             {"@type": "Service", "name": "Free home value report", "serviceType": "Comparative market analysis",
              "provider": {"@id": f"{SITE}/#roy"}, "areaServed": [{"@type": "City", "name": f"{c}, CA"} for c in CITY_NAMES]}]
    options = "".join(f"<option>{o}</option>" for o in ["Just curious", "In the next 3 months", "3 to 6 months", "6 to 12 months", "More than a year"])
    timing = f'<div class="f full"><label for="hv-when">When might you sell?</label><select id="hv-when" name="timeline">{options}</select></div>'
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>Home value</nav>
    <p class="eyebrow">Free home value report</p>
    <h1 class="ph1">What's my home worth?</h1>
    <p class="lede">Not an algorithm. A real number from a local listing agent, built from the homes that actually sold near you, usually within one business day.</p>
  </div>
</section>
<section class="sec formsec">
  <div class="wrap two">
    <div class="prose">
      <h2 class="h small">What you'll get</h2>
      <ul class="ticks">
        <li>A value range for your home based on recent nearby sales</li>
        <li>The comparable sales I used, so you can see the math</li>
        <li>What buyers in your neighborhood are paying extra for right now</li>
        <li>The upgrades worth doing before you sell, and the ones to skip</li>
        <li>How Zillow Showcase would feature your home</li>
        <li>An honest answer on timing, with no pressure to list</li>
      </ul>
      <p>Prefer to talk? Call or text me at <a href="tel:{ROY['tel']}">{ROY['phone']}</a>.</p>
    </div>
    {lead_form("hv", "Website - Home Value", "", address_label="Your home's address", address_required=True, button="Get my home value", extra=timing)}
  </div>
</section>
{faq_block(faqs, "Home value questions")}
{cities_block()}"""
    return page("What's My Home Worth? Free Orange County Home Value | Roy Quick",
                "Get a free, no-obligation home value from Roy Quick, Orange County Realtor® with LUXRE Realty. Real comps from San Clemente to Irvine, usually within one business day.",
                "/home-value/", body, current="home-value", graph=graph,
                contact={"heading": "Rather just talk it through?", "source": "Website - Home Value", "default": "Get a home value"})


def didnt_sell():
    reasons = [("The price was too high", "The price was off", "It sat while buyers chose homes that felt like better value."),
               ("Not enough showings", "Too few showings", "Not enough buyers or agents came through the door."),
               ("Weak photos or marketing", "Weak marketing", "The photos, video or online presence didn't do it justice."),
               ("My agent didn't communicate", "Poor communication", "You rarely heard from your agent or didn't know the plan."),
               ("Offers fell through", "Offers fell apart", "Buyers backed out, or escrow didn't close."),
               ("Not sure", "I'm not sure", "You want an honest second opinion on what happened.")]
    rb = "\n".join(f'<button class="reason" type="button" aria-pressed="false" data-reason="{esc(v)}"><strong>{t}</strong><span>{d}</span></button>' for v, t, d in reasons)
    plan = [("Pricing", "A pricing and showing strategy", "A detailed look at what sold, what didn't, and why, so your home comes back priced to draw buyers in."),
            ("Presentation", "First-class photos and print", "Professional photography and printed materials. I invest in your listing up front, even though I'm not paid until closing."),
            ("Marketing", "360° marketing", "Print, direct mail, digital and social media, plus my network of agents, before your home even hits the market again."),
            ("Exposure", "Expanded syndication", "Beyond the MLS, your home can be featured on outlets like the Wall Street Journal, Robb Report, Unique Homes and MarketWatch."),
            ("Targeting", "Wealth-based buyer targeting", "We use Wealth Engine, drawing on over 100,000 data points, to put your home in front of qualified buyers."),
            ("Online", "Your home's own website and video", "A single-property website that captures every interested buyer, plus a video feature on my channels."),
            ("Reach", "International exposure", "Marketing to over 100 countries, including the international MLS."),
            ("Negotiation", "Offers that close", "I vet buyers and their agents closely and dig into every offer, so you get the most money on terms that make it to the finish line."),
            ("Savings", "Commission savings", "When I bring the buyer myself and represent both sides, I pass a commission discount on to you.")]
    pl = "\n".join(f'<div><span class="k">{k}</span><h3>{t}</h3><p>{p}</p></div>' for k, t, p in plan)
    faqs = [
        ("Why didn't my house sell?",
         "In my experience it almost always comes down to one of four things: price, presentation, exposure or communication. The market tells you which one by how many showings and offers you got. I'll review your listing history with you and give you a straight answer."),
        ("How soon can I relist after my listing expires?",
         "As soon as your previous listing agreement has ended or been cancelled, you're free to sign with a new agent and relist. Coming back with new photos, a new price strategy and fresh marketing gives you the best chance of a new first impression."),
        ("Should I lower my price to relist?",
         "Not always. Sometimes the price was right and the marketing or presentation was the problem. I'll show you the comparable sales so you can decide with real numbers."),
        ("What if I'm not happy with you either?",
         "You can cancel. My Easy-Exit Listing Agreement means if you're not happy with my service, you're not locked in. I'd rather earn your business every week."),
    ]
    graph = [crumbs_ld([("Home", "/"), ("Didn't sell the first time?", "/didnt-sell/")]), faq_ld(faqs)]
    contact_pref = """<div class="f full"><span class="legend">Best way to reach you</span>
          <div class="choice"><label><input type="radio" name="contact_pref" value="Call me" checked> Call</label><label><input type="radio" name="contact_pref" value="Text me"> Text</label><label><input type="radio" name="contact_pref" value="Email me"> Email</label></div>
        </div><input type="hidden" name="reason" class="reason-field">"""
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>Didn't sell the first time?</nav>
    <p class="eyebrow">Expired &amp; cancelled listings</p>
    <h1 class="ph1">Didn't sell the first time?</h1>
    <p class="lede">Your home didn't sell. That doesn't mean it can't. Most homes come off the market for a reason that can be fixed. Tell me what you think went wrong, and I'll show you the plan to fix it.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">Step one</p><h2 class="h">What do you think went wrong?</h2></div>
    <div class="reasons" role="group" aria-label="Why didn't your home sell?">{rb}</div>
    <div class="two formsec" style="margin-top:56px">
      <div class="prose"><h2 class="h small">Tell me about your home</h2><p>I'll look at your listing history and what's sold around you, then reach out the way you prefer. No pressure and no obligation.</p><p class="picked">Choose a reason above, or just fill this in.</p></div>
      {lead_form("ds", "Website - Didn't Sell", "", address_required=True, button="Send to Roy", extra=contact_pref)}
    </div>
  </div>
</section>
{showcase_band(dark=True)}
<section class="sec bone">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">How I relist your home</p><h2 class="h">A fresh start, with a real plan behind it</h2></div>
    <div class="plan">{pl}</div>
    <div class="exit"><span class="seal">Easy exit</span><div><h3>Cancel anytime. No fees, no hard feelings.</h3><p>You've already been through one listing that didn't work. With my Easy-Exit Listing Agreement, if you're not happy with my service, you can cancel. I'd rather earn your business every week than lock you in.</p></div></div>
  </div>
</section>
{faq_block(faqs, "Relisting questions")}"""
    return page("Didn't Sell the First Time? Relist Your Orange County Home | Roy Quick",
                "Expired or cancelled listing in Orange County? Roy Quick, Realtor® with LUXRE Realty, shows you why it didn't sell and relists it with a fresh plan. Cancel anytime.",
                "/didnt-sell/", body, current="didnt-sell", graph=graph,
                contact={"heading": "Let's get your home sold this time.", "source": "Website - Didn't Sell", "default": "My home didn't sell"})


def city_page(c):
    n = c["name"]
    faqs = [
        (f"How much is my {n} home worth?",
         f"It depends on your exact street, size, condition and the homes that sold near you in the last few months. I'll prepare a free home value for your {n} home with the comparable sales behind it, usually within one business day. <a href=\"/home-value/\">Request yours here</a>."),
        (f"How long does it take to sell a home in {n}?",
         f"Well-priced, well-presented homes in {n} can go under contract quickly, while overpriced homes sit. The current pace changes month to month, so I'll give you the latest MLS numbers for your neighborhood before we set a price. My weekly <a href=\"/market-updates/\">market updates</a> cover the trends."),
        (f"What does it cost to sell a house in {n}?",
         "Typical seller costs include the listing commission (always negotiable), escrow and title fees, the Orange County documentary transfer tax of $1.10 per $1,000 of the sale price, any HOA transfer and document fees, and agreed-upon repairs or credits. I'll give you a seller net sheet so you know your bottom line before you list."),
        (f"Do you help {n} homeowners whose listing expired?",
         f"Yes. Relisting homes that didn't sell the first time is something I specialize in. <a href=\"/didnt-sell/\">See my relist plan</a>."),
    ]
    path = f"/sell/{c['slug']}/"
    graph = [crumbs_ld([("Home", "/"), ("Sell", "/home-value/"), (f"Sell your home in {n}", path)]), faq_ld(faqs),
             {"@type": "Service", "name": f"Home selling and listing services in {n}, CA", "serviceType": "Real estate listing agent",
              "provider": {"@id": f"{SITE}/#roy"}, "areaServed": {"@type": "City", "name": f"{n}, CA"}}]
    hoods = "".join(f"<li>{esc(h)}</li>" for h in c["hoods"])
    angle = "".join(f'<div class="step"><span class="num">0{i+1}</span><h3>{t}</h3><p>{p}</p></div>' for i, (t, p) in enumerate(c["angle"]))
    if c["photo"]:
        pid, alt, who, link = c["photo"]
        heroimg = f'<figure class="cityimg"><img src="{esc(ux(pid, 1800))}" alt="{esc(alt)}" width="1800" height="900"><figcaption>Photo: <a href="{link}" rel="nofollow noopener" target="_blank">{esc(who)}</a> on Unsplash</figcaption></figure>'
        og = ux(pid, 1200)
    else:
        heroimg, og = "", None
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>Sell<span aria-hidden="true">/</span>{n}</nav>
    <p class="eyebrow">{n}, CA · {c['zips']}</p>
    <h1 class="ph1">Selling your home in {n}</h1>
    <p class="lede">{esc(c['tag'])} Here's how I help {n} homeowners sell for top dollar, with a plan built for this city.</p>
    <div class="cta-row"><a class="btn btn-gold" href="/home-value/">What's my {n} home worth?</a><a class="btn btn-line" href="tel:{ROY['tel']}">Call {ROY['phone']}</a></div>
  </div>
</section>
{heroimg}
<section class="sec">
  <div class="wrap two">
    <div><p class="eyebrow">{n} listing agent</p><h2 class="h">Your {n} sale, done right</h2></div>
    <div class="prose"><p class="big">{esc(c['intro'])}</p>
    <p>Every {n} listing I take gets Zillow Showcase, a custom price strategy, professional photos and video, a single-property website, social media reach across Orange County, and LUXRE Realty's syndication network. And you'll always know where things stand.</p></div>
  </div>
</section>
<section class="sec bone">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">What I do for {n} sellers</p><h2 class="h">Built for this market</h2></div>
    <div class="steps">{angle}</div>
  </div>
</section>
{showcase_band(dark=True)}
<section class="sec">
  <div class="wrap two">
    <div><p class="eyebrow">Neighborhoods</p><h2 class="h">Where I sell in {n}</h2></div>
    <div><ul class="hoods">{hoods}</ul><p class="note">Don't see your neighborhood? I sell throughout {n} and the rest of Orange County.</p></div>
  </div>
</section>
{didnt_sell_teaser()}
{faq_block(faqs, f"Selling in {n}: common questions")}
{cities_block(exclude=c['slug'])}"""
    return page(f"Sell Your {n} Home | {n} Listing Agent Roy Quick, Realtor®",
                f"Thinking of selling in {n}, CA? Roy Quick, Realtor® with LUXRE Realty, prices, markets and sells {n} homes for top dollar. Get a free {n} home value today.",
                path, body, current=c["slug"], og_image=og, graph=graph,
                contact={"heading": f"Thinking about selling in {n}?", "source": f"Website - {n}", "default": "Sell"})


def about():
    profiles = "".join(f'<li><a href="{u}" target="_blank" rel="noopener me">{n}</a></li>' for n, u in PROFILES)
    graph = [crumbs_ld([("Home", "/"), ("About Roy", "/about/")]),
             {"@type": "ProfilePage", "url": f"{SITE}/about/", "mainEntity": {"@id": f"{SITE}/#person"}}]
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>About</nav>
    <p class="eyebrow">About Roy Quick</p>
    <h1 class="ph1">Listed right. <em>Sold Quick.</em></h1>
    <p class="lede">Orange County Realtor® and listing agent with LUXRE Realty, based in San Clemente.</p>
  </div>
</section>
<section class="sec story">
  <div class="wrap two">
    <figure class="aboutimg"><img src="/roy.jpg" alt="Roy Quick at the San Clemente Pier" width="1100" height="1650" loading="lazy"><figcaption>San Clemente Pier, my hometown beach.</figcaption></figure>
    <div class="prose">
      <p class="big">Selling your home is a big deal. It's memories, it's your next chapter, and it's a lot of money on the line.</p>
      <p>I'm Roy Quick, an Orange County Realtor® and listing agent with LUXRE Realty, and helping homeowners sell their homes is what I do. I live in San Clemente, my office is at 222 Avenida Del Mar, and I serve sellers in San Clemente, Dana Point, San Juan Capistrano, Mission Viejo, Laguna Niguel, Irvine, Orange and across the county.</p>
      <p>I got into real estate because the people I looked up to growing up were in this business. I saw how much a great agent could do for a family, and I wanted to be that person for others while building something for my own family.</p>
      <p>Whether you're listing for the first time or your home didn't sell the first time around, you'll get a clear pricing strategy, marketing that gets eyes on your home, and communication you can count on, so you're never left wondering what's next.</p>
      <p>I'm a licensed California real estate salesperson (DRE# {ROY['dre']}), a member of the National Association of REALTORS®, and a member of the California Regional MLS.</p>
    </div>
  </div>
</section>
<section class="sec bone">
  <div class="wrap">
    <div class="shead"><p class="eyebrow">How I work</p><h2 class="h">What you can count on</h2></div>
    <div class="values">
      <div><h3>Here to serve</h3><p>My faith shapes how I work: honesty, integrity, and putting others first. You get those values whatever you believe.</p></div>
      <div><h3>Your interests first</h3><p>I take my fiduciary duty seriously. Your goals come before my commission, every time.</p></div>
      <div><h3>Always reachable</h3><p>You'll always know where things stand. I answer my phone and return every message, usually the same day.</p></div>
      <div><h3>Relationships for life</h3><p>A closing is the start of a friendship, not the end of a transaction.</p></div>
    </div>
  </div>
</section>
<section class="sec reviews" id="reviews">
  <div class="wrap two">
    <div><p class="eyebrow">Reviews</p><h2 class="h">5.0 stars on Google</h2></div>
    <div class="prose">
      <p class="stars big" aria-label="5 out of 5 stars">★★★★★</p>
      <p>Every review comes from a real client. Read them on my Google profile, and if we've worked together, I'd be grateful if you'd add yours.</p>
      <div class="cta-row"><a class="btn btn-dark" href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Read my Google reviews</a></div>
      <p class="lbl2">Find me online</p>
      <ul class="profiles">{profiles}</ul>
    </div>
  </div>
</section>
{luxre_band()}"""
    return page("About Roy Quick | Orange County Realtor® & Listing Agent, LUXRE Realty",
                "Meet Roy Quick, Orange County Realtor® and listing agent with LUXRE Realty in San Clemente. Clear pricing, real marketing and communication you can count on. 5.0 on Google.",
                "/about/", body, current="about", graph=graph)


def listings_page():
    graph = [crumbs_ld([("Home", "/"), ("Listings", "/listings/")])]
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>Listings</nav>
    <p class="eyebrow">Listings</p>
    <h1 class="ph1">My listings &amp; recent sales</h1>
    <p class="lede">Ask me about any of these and I'll get back to you the same day. Thinking of selling? Yours could be next.</p>
  </div>
</section>
<section class="sec"><div class="wrap">
{listings_block(show_head=False)}
<div class="cta-row"><a class="btn btn-dark" href="/home-value/">What's my home worth?</a><a class="btn btn-line-dark" href="https://luxrerealty.com/properties/sale" target="_blank" rel="noopener">LUXRE Realty listings</a></div>
</div></section>"""
    return page("Roy Quick Listings | Homes for Sale & Recent Sales | LUXRE Realty",
                "Current listings and recent sales from Roy Quick, Orange County Realtor® with LUXRE Realty. Ask about any property or get a free value for your own home.",
                "/listings/", body, current="listings", graph=graph)


def home_search():
    graph = [crumbs_ld([("Home", "/"), ("Home search", "/home-search/")])]
    areas = "".join(f"<option>{c}</option>" for c in CITY_NAMES + ["Somewhere else in Orange County"])
    extra = f"""<div class="f"><label for="hs-area">Area</label><select id="hs-area" name="area">{areas}</select></div>
      <div class="f"><label for="hs-budget">Budget</label><input id="hs-budget" name="budget" placeholder="e.g. up to $1.5M"></div>
      <div class="f"><label for="hs-beds">Beds</label><input id="hs-beds" name="beds" placeholder="e.g. 3+"></div>
      <div class="f"><label for="hs-sell">Do you also need to sell?</label><select id="hs-sell" name="also_selling"><option>No</option><option>Yes, I need to sell first</option><option>Maybe</option></select></div>"""
    body = f"""<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>Home search</nav>
    <p class="eyebrow">Home search</p>
    <h1 class="ph1">Find your next home</h1>
    <p class="lede">Live MLS search is coming to this page soon. Until then, tell me what you're looking for and I'll send you matching homes from the MLS, including new listings the day they hit the market.</p>
  </div>
</section>
<section class="sec formsec"><div class="wrap two">
  <div class="prose"><h2 class="h small">Tell me what you want</h2><p>I'll set up a personal MLS search for you and send homes that actually fit. And if you need to sell your current home first, I'll plan both moves together so the timing works.</p>
  <p><a href="https://luxrerealty.com/properties/sale" target="_blank" rel="noopener">Browse LUXRE Realty listings</a> in the meantime.</p></div>
  {lead_form("hs", "Website - Home Search", "", address_label="Current home address, if you're also selling", button="Send me homes", extra=extra)}
</div></section>
<section class="sec bone"><div class="wrap">{listings_block()}</div></section>"""
    return page("Orange County Home Search | Roy Quick, Realtor® – LUXRE Realty",
                "Search for homes in San Clemente, Dana Point, Irvine and across Orange County with Roy Quick, Realtor® with LUXRE Realty. Get matching MLS listings sent to you.",
                "/home-search/", body, current="home-search", graph=graph,
                contact={"heading": "Buying and selling at the same time?", "sub": "I'll map out both moves so you're never stuck between homes.", "source": "Website - Home Search", "default": "Buy"})


def sell_2027():
    """Ad landing page for Instagram and Facebook. Not in the menu or sitemap, and noindex:
    people only reach it from an ad, a caption or a link. Update the numbers when they get old."""
    title = "Thinking of Selling in 2027? Let's Talk | Roy Quick, Orange County Listing Agent"
    desc = "Orange County homeowners: find out what your home could sell for in 2027 and when to list. Free, with no pressure, from Roy Quick, listing agent with LUXRE Realty."
    v = "20261221d"
    picks = "".join(f'<label><input type="radio" name="timeline" value="{x}">{x}</label>'
                    for x in ["January to March", "Spring or summer", "Later in 2027", "Just curious"])
    faqs = [
        ("Do I have to decide anything now?",
         "No. Most people I talk to are still months out. We go over your home and your timing, you get a number and a plan, and you decide what to do with it."),
        ("When is the best time to list in 2027?",
         "It depends on your home and your next move. Spring usually brings more buyers, and it also brings more homes to compete with. I'll show you both sides for your neighborhood so you can pick."),
        ("What does it cost to talk?",
         "Nothing. The home value and the plan are free. If you decide to sell with me, we agree on the commission in writing before you sign, and commissions are always negotiable."),
        ("Which parts of Orange County do you cover?",
         "All of it, from San Clemente to La Habra and Seal Beach to Rancho Santa Margarita. Every price is built from the sales in your own neighborhood."),
    ]
    faq_items = "\n".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    # View counts and 30-day totals: Roy's Instagram Insights, Dec. 21, 2026. Update them together.
    reels = [("Dg_ttVsyOTA", "A $1.3M San Clemente fixer", "37.5K views"), ("DeDVW3mya23", "A $1.2M fixer with ocean views", "10.6K views"),
             ("DdDQclAS4MN", "You live where people vacation", "5K views"), ("DaCCgs-SZC5", "Listing photo day with LUXRE", ""),
             ("DczsLIKS_v_", "New construction in San Clemente", ""), ("Dgq7TegSHEJ", "Touring a home under $3M", "")]
    reel_cards = "\n".join(
        f'<a class="reel" href="https://www.instagram.com/reel/{rid}/" target="_blank" rel="noopener"><span class="rimg"><img src="/assets/reels/{rid}.jpg" alt="Instagram reel: {esc(t)}" width="540" height="960" loading="lazy"><span class="play" aria-hidden="true"></span>{f"<b>{n}</b>" if n else ""}</span><span class="lp-cap">{esc(t)}</span></a>'
        for rid, t, n in reels)
    reviews = [("Ryan Winners", "Roy has been absolutely great to work with from start to finish. He’s knowledgeable, professional, responsive, and genuinely cares about his clients."),
               ("Alijah Sadler", "Very knowledgeable, and great communication. I appreciated how straightforward Roy was from our first conversation."),
               ("Jose Sal", "Roy explain to me the whole process and how everything works.")]
    review_cards = "\n".join(f'<figure><p class="stars" aria-label="5 out of 5 stars">★★★★★</p><blockquote>“{q}”</blockquote><figcaption>{n}, Google review</figcaption></figure>' for n, q in reviews)
    work = [("1272 &amp; 1274 W Court St", "Los Angeles", "In escrow", "Representing seller and buyer"), ("772 Saint Alban Rd", "San Jacinto", "In escrow", "Representing the seller"),
            ("2117 N Orange Olive Rd", "Orange", "For sale", "Representing the seller"), ("811 E Burton Ave", "Orange", "Closed November 2026", "Represented the buyers")]
    work_rows = "\n".join(f"<li><strong>{ad}<small>{c}</small></strong><span>{st}<small>{side}</small></span></li>" for ad, c, st, side in work)
    holds = [("I have a low mortgage rate", "That's a real cost, so we put it on paper. I'll estimate what you'd walk away with after the sale, and you compare that with staying put. Sometimes keeping the house is the better move, and I'll say so."),
             ("My home needs work", "It may need less than you think. I'll walk through it with you and sort the list into what pays you back, what a buyer can take on, and what to leave alone."),
             ("I don't know what it's worth", "That's the first thing we fix. I'll send you a price range with the nearby sales behind it, so you're working from real numbers."),
             ("I need time to find my next place", "You can ask for more time as part of the deal. Sellers often negotiate a longer escrow, or stay in the home for a while after closing."),
             ("I tried before and it didn't sell", "I'll go through what held it back, whether that was price, photos, exposure or communication, and show you what I'd do differently this time."),
             ("I'm waiting for the right time", "Then let's get you ready now. Knowing your number and finishing the small repairs early means you can list when the timing suits you.")]
    hold_items = "\n".join(f"<details{' open' if i == 0 else ''} name=\"hold\"><summary>{esc(q)}</summary><p>{esc(t)}</p></details>" for i, (q, t) in enumerate(holds))
    css = f'<link rel="stylesheet" href="/assets/sell-2027.css?v={v}">\n'
    top = head(title, desc, "/sell-2027/", f"{SITE}/assets/sell-2027-share.jpg", extra_head=css).replace(
        'content="index,follow,max-image-preview:large"', 'content="noindex,follow"')
    return f"""{top}
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="lp-bar">
  <div class="bar">
    <a class="brand" href="/" aria-label="Roy Quick Real Estate, home"><img src="/logo-light.png" alt="" width="48" height="45"><span>Roy Quick<small>Listing agent · DRE# {ROY['dre']}</small></span></a>
    <span class="luxre-logo"><img src="/assets/luxre-logo-light.png" alt="LUXRE Realty" width="120" height="62"></span>
  </div>
</header>
<main id="main">
<section class="lp-hero" id="start">
  <div class="wrap">
    <div>
      <p class="eyebrow">Orange County homeowners</p>
      <h1>Thinking of selling in <em>2027?</em></h1>
      <p class="lede">Let's talk. I'll tell you what your home could sell for, what's worth fixing first, and when I'd list it. It's free, and there's no pressure to sell.</p>
      <div class="lp-who">
        <img src="/assets/roy-avatar.jpg" alt="Roy Quick" width="64" height="64">
        <p><strong>You'll talk to me, Roy.</strong><span>Orange County listing agent with LUXRE Realty. <a href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">5.0 on Google</a></span></p>
      </div>
    </div>
    <form class="lead-form lp-form" data-lead data-source="Website - Sell 2027 Ad" novalidate>
      <input type="hidden" name="looking_to" value="Sell"><input type="hidden" name="campaign" value="">
      <div class="step1">
        <div><h2>What could your home sell for?</h2><p class="sub">Two quick questions, then I'll get to work on your number.</p>
        <p class="legend" id="lp-when">When are you thinking of selling?</p>
        <div class="picks" role="radiogroup" aria-labelledby="lp-when">{picks}</div></div>
        <div class="f"><label for="lp-address">Your home's address</label><input id="lp-address" name="address" autocomplete="street-address" required></div>
        <p class="err1" data-err1 role="alert" hidden></p>
        <button class="btn btn-gold" type="button" data-next>Next</button>
      </div>
      <div class="step2" hidden>
        <div><h2 tabindex="-1">Where should I send it?</h2><p class="sub">I'll reach out myself, usually the same day.</p></div>
        <div class="f"><label for="lp-name">Name</label><input id="lp-name" name="name" autocomplete="name" required></div>
        <div class="f"><label for="lp-phone">Phone</label><input id="lp-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="f"><label for="lp-email">Email</label><input id="lp-email" name="email" type="email" autocomplete="email"></div>
        <label class="check" for="lp-sms"><input type="checkbox" id="lp-sms" name="sms_consent" value="yes"> <span>Yes, Roy Quick may text me about my real estate needs at the number above. Message frequency varies. Message and data rates may apply. Reply STOP to opt out or HELP for help. Consent is not required to work with me.</span></label>
        <div class="hp" aria-hidden="true"><label for="lp-website">Leave this empty</label><input id="lp-website" name="website" tabindex="-1" autocomplete="off"></div>
        <p class="err" role="alert" hidden></p>
        <button class="btn btn-gold" type="submit">Let's talk</button>
        <p class="fine">By sending this, you agree that Roy Quick may contact you by phone or email about your request. See the <a href="/privacy.html">Privacy Policy</a>.</p>
        <button class="lp-back" type="button" data-back>Back</button>
      </div>
    </form>
  </div>
</section>

<section class="lp-sec">
  <div class="wrap">
    <div class="shead"><h2 class="h">What 2026 tells us about 2027</h2>
    <p class="lede" style="margin-top:16px">Across Orange County, prices held and homes that sold went quickly. But more listings also came off the market without selling.</p></div>
    <dl class="lp-nums">
      <div><dt>$1.4M</dt><dd>median price for a single-family home in November, flat from a year ago</dd></div>
      <div><dt>26 days</dt><dd>on the market for the typical home that sold in November</dd></div>
      <div><dt>332</dt><dd>listings expired without selling in November, up 20% from a year ago</dd></div>
    </dl>
    <p class="lp-real">The difference usually comes down to the price you start at, how the home shows, and who sees it. That's what we'd work out before you list.</p>
    <p class="note">Orange County, November 2026. Median price: California Association of REALTORS®, existing single-family homes. Days on market and expired listings: CRMLS data compiled by Just Appraisals, Dec. 7, 2026. Past results don't predict what any one home will sell for.</p>
  </div>
</section>

<section class="lp-sec sec bone" style="padding-block:clamp(60px,8vw,112px)">
  <div class="wrap">
    <div class="shead"><h2 class="h">How we'd get there</h2></div>
    <div class="steps">
      <div class="step"><span class="num">1</span><h3>Know your number</h3><p>I look at what sold near you, what didn't, and why. You see the sales behind the price, so you can check my math.</p></div>
      <div class="step"><span class="num">2</span><h3>Get the home ready</h3><p>I walk through it with you and point out what buyers will pay more for, and what you can leave alone.</p></div>
      <div class="step"><span class="num">3</span><h3>Launch it right</h3><p>Professional photos and video, Zillow Showcase, and social media. Then I vet the buyers, negotiate, and update you every week until it closes.</p></div>
    </div>
  </div>
</section>

<section class="lp-sec lp-reels" id="reels">
  <div class="wrap">
    <div class="shead"><h2 class="h">How I get homes seen</h2>
    <p class="lede" style="margin-top:16px">A sign in the yard reaches your street. My videos reach people who've never heard of me, and that's where new buyers come from.</p></div>
    <dl class="lp-nums lp-four">
      <div><dt>58K+</dt><dd>views in the last 30 days</dd></div>
      <div><dt>22K+</dt><dd>people reached in the last 30 days</dd></div>
      <div><dt>76%</dt><dd>of those views came from people who don't follow me</dd></div>
      <div><dt>37.5K</dt><dd>views on my top recent reel</dd></div>
    </dl>
    <div class="reelrow" tabindex="0" role="region" aria-label="Instagram reels">{reel_cards}</div>
    <p class="note">From Instagram Insights for @roysoldquick, Instagram and Facebook combined, Dec. 21, 2026. The reels show homes and places around Orange County, not only my listings.</p>
    <div class="cta-row"><a class="btn btn-gold" href="#start">Get my number</a><a class="btn btn-line-dark" href="https://www.instagram.com/roysoldquick/" target="_blank" rel="noopener">See more on Instagram</a></div>
  </div>
</section>

<section class="lp-sec lp-meet bone">
  <div class="wrap two">
    <img src="/roy.jpg" alt="Roy Quick near the San Clemente Pier" width="1100" height="1650" loading="lazy">
    <div class="prose">
      <h2 class="h">Hi, I'm Roy</h2>
      <p class="big">Selling your home is a big deal. It's memories, it's your next chapter, and it's a lot of money on the line.</p>
      <p>I'm a listing agent. Helping homeowners sell is what I do every day, all over Orange County. When you call, you get me, and I'll be straight with you about price and timing, even if the answer is to wait.</p>
      <p>If you list with me and I'm not delivering, you can cancel anytime. I'd rather earn it than lock you in.</p>
      <p class="sig">Roy Quick</p>
    </div>
  </div>
</section>

<section class="lp-sec lp-proof">
  <div class="wrap">
    <div class="shead"><h2 class="h">What clients say</h2></div>
    <div class="lp-revs">{review_cards}</div>
    <p class="note">Excerpts from my <a href="{GOOGLE_REVIEWS}" target="_blank" rel="noopener">Google reviews</a>: 5.0 stars from 3 reviews as of Dec. 21, 2026.</p>
    <h3 class="lp-h3">What I've been working on</h3>
    <ul class="lp-work">{work_rows}</ul>
  </div>
</section>

{showcase_band()}

{luxre_band()}

<section class="lp-sec lp-hold">
  <div class="wrap two">
    <div><h2 class="h">What's holding you back?</h2>
    <p class="lede" style="margin-top:16px">Tap the one that sounds like you.</p>
    <div class="cta-row"><a class="btn btn-gold" href="#start">Talk it through</a></div></div>
    <div class="faq">{hold_items}</div>
  </div>
</section>

<section class="sec faqsec lp-sec" style="padding-block:clamp(60px,8vw,112px)"><div class="wrap two">
  <h2 class="h">Good questions to ask first</h2>
  <div class="faq">{faq_items}</div>
</div></section>

<section class="lp-end">
  <div class="wrap">
    <h2>Let's talk about your 2027</h2>
    <p>Send me your address and I'll get started, or call or text me at {ROY['phone']}.</p>
    <div class="cta-row"><a class="btn btn-gold" href="#start">Get my number</a><a class="btn btn-line" href="tel:{ROY['tel']}">Call Roy</a></div>
  </div>
</section>
</main>
<footer class="lp-foot"><div class="wrap">
  <p><strong>Roy Quick, Realtor®</strong> · CA DRE# {ROY['dre']} · <strong>LUXRE Realty, Inc.</strong> · CA DRE# 01897290 · {ROY['street']}, {ROY['city']}, CA {ROY['zip']}</p>
  <p>Roy Quick is a licensed real estate salesperson with LUXRE Realty, Inc., which is responsible for this advertising. Home value estimates are not appraisals. Information is deemed reliable but not guaranteed. If your home is already listed with another broker, this is not meant as a solicitation. Equal Housing Opportunity.</p>
  <p><a href="/privacy.html">Privacy Policy &amp; Terms</a> · <a href="/privacy.html#accessibility">Accessibility</a> · © {dt.date.today().year} Roy Quick Real Estate</p>
</div></footer>
<aside class="callcard" aria-label="Call or text Roy">
  <button class="cc-close" type="button" aria-label="Hide">×</button>
  <img src="/assets/roy-avatar.jpg" alt="" width="52" height="52">
  <div class="cc-text"><strong>Talk to Roy</strong><span>Usually replies the same day</span></div>
  <div class="cc-btns"><a href="tel:{ROY['tel']}">Call</a><a href="sms:{ROY['tel']}">Text</a></div>
</aside>
<script src="/assets/sell-2027.js?v={v}" defer></script>
<script src="/assets/site.js?v={v}" defer></script>
</body>
</html>
"""


def static_pages():
    pages = {"index.html": home(), "home-value/index.html": home_value(), "didnt-sell/index.html": didnt_sell(),
             "about/index.html": about(), "listings/index.html": listings_page(), "home-search/index.html": home_search(),
             "sell-2027/index.html": sell_2027()}  # ad page: left out of STATIC_URLS on purpose
    for c in CITIES:
        pages[f"sell/{c['slug']}/index.html"] = city_page(c)
    return pages


STATIC_URLS = ["/", "/home-value/", "/didnt-sell/", "/about/", "/listings/", "/home-search/"] + [f"/sell/{c['slug']}/" for c in CITIES]


def write_static(keep_posts_block=True):
    """Write every static page. The homepage keeps whatever latest-posts block build.py injected."""
    import re
    for rel, text in static_pages().items():
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if rel == "index.html" and keep_posts_block and out.exists():
            old = out.read_text(encoding="utf-8")
            m = re.search(r"<!-- LATEST_POSTS_START -->.*?<!-- LATEST_POSTS_END -->", old, re.S)
            if m:
                text = text.replace("<!-- LATEST_POSTS_START -->\n<!-- LATEST_POSTS_END -->", m.group(0))
        out.write_text(text, encoding="utf-8")
    return list(static_pages().keys())


if __name__ == "__main__":
    print("Wrote:", ", ".join(write_static()))
