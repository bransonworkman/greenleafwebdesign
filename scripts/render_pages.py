#!/usr/bin/env python3
"""Render the static Greenleaf mockup. Facts come from greenleafpc.com."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PHONE = "623-399-9970"
TEL = "tel:6233999970"
ADDRESS = "31 W Lone Cactus Rd #5, Phoenix, AZ 85027"
HOURS = "Monday–Saturday, 8 AM–5 PM. Sunday closed."

SURPRISE = ["Avondale", "Buckeye", "El Mirage", "Glendale", "Goodyear", "Litchfield Park", "Peoria", "Sun City", "Sun City West", "Surprise", "Waddell"]
MESA = ["Apache Junction", "Chandler", "Gilbert", "Guadalupe", "Mesa", "Queen Creek", "San Tan Valley"]
PHOENIX = ["Ahwatukee", "Anthem", "Cave Creek", "Deer Valley", "Desert Ridge", "Fountain Hills", "Happy Valley", "New River", "Norterra", "North Phoenix", "Paradise Valley", "Phoenix", "Scottsdale", "Tempe", "Tolleson", "Tramonto"]


def head(title, description):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(current):
    def cur(key):
        return ' class="is-current" aria-current="page"' if current == key else ""

    def sub(key):
        return ' class="is-current" aria-current="page"' if current == key else ""

    services_cur = "is-current" if current in {"services", "pest", "termite", "rodent", "weed"} else ""
    return f"""<header class="site-header">
  <div class="nav-inner">
    <a class="logo" href="/"><img src="/images/logo.webp" alt="Greenleaf Pest Control" width="196" height="43"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="site-nav" aria-label="Primary">
      <div class="nav-drop">
        <a href="/services/" class="{services_cur}">Services</a>
        <div class="nav-sub">
          <a href="/services/pest-control.html"{sub("pest")}>Pest control</a>
          <a href="/services/termite-control.html"{sub("termite")}>Termite control</a>
          <a href="/services/rodent-control.html"{sub("rodent")}>Rodent control</a>
          <a href="/services/weed-control.html"{sub("weed")}>Weed control</a>
        </div>
      </div>
      <a href="/about.html"{cur("about")}>About</a>
      <a href="/areas.html"{cur("areas")}>Areas</a>
      <a href="/offers.html"{cur("offers")}>Offers</a>
      <a href="/faq.html"{cur("faq")}>FAQ</a>
      <a href="/contact.html"{cur("contact")}>Contact</a>
    </nav>
    <a class="nav-call" href="{TEL}">Call {PHONE}</a>
  </div>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img src="/images/logo.webp" alt="" width="180" height="39" style="filter: brightness(0) invert(1); height: 36px; width: auto;">
      <p>Locally owned pest control for homes and businesses across the Phoenix metro. Serving Arizona since 2003. License #8238.</p>
    </div>
    <div>
      <h2>Services</h2>
      <ul>
        <li><a href="/services/pest-control.html">Pest control</a></li>
        <li><a href="/services/termite-control.html">Termite control</a></li>
        <li><a href="/services/rodent-control.html">Rodent control</a></li>
        <li><a href="/services/weed-control.html">Weed control</a></li>
      </ul>
    </div>
    <div>
      <h2>Company</h2>
      <ul>
        <li><a href="/about.html">About</a></li>
        <li><a href="/areas.html">Service areas</a></li>
        <li><a href="/offers.html">Special offers</a></li>
        <li><a href="/faq.html">FAQ</a></li>
        <li><a href="/contact.html">Contact</a></li>
        <li><a href="https://greenleafpest.pestportals.com/landing/index" target="_blank" rel="noopener">Customer portal</a></li>
      </ul>
    </div>
    <div>
      <h2>North Phoenix office</h2>
      <p>{ADDRESS}<br>{HOURS}<br><a href="{TEL}">{PHONE}</a></p>
    </div>
  </div>
  <div class="wrap legal">
    <span>© 2026 Greenleaf Pest Control. Design mockup for the team. Facts are from the current site.</span>
    <a href="https://www.greenleafpc.com/privacy-policy" target="_blank" rel="noopener">Privacy policy</a>
  </div>
</footer>
<script src="/js/site.js"></script>
</body>
</html>
"""


def crumbs(items):
    parts = ['<a href="/">Home</a>']
    for i, (href, label) in enumerate(items):
        if i == len(items) - 1 or not href:
            parts.append(label)
        else:
            parts.append(f'<a href="{href}">{label}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"


def faq_block(pairs, open_first=True):
    bits = ['<div class="faq">']
    for i, (q, a) in enumerate(pairs):
        opened = " open" if open_first and i == 0 else ""
        bits.append(f"<details{opened}><summary>{q}</summary><p>{a}</p></details>")
    bits.append("</div>")
    return "\n".join(bits)


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html)
    print(rel)


def page(rel, title, description, current, main, extra_head=""):
    html = head(title, description).replace("</head>", extra_head + "\n</head>", 1)
    write(rel, html + nav(current) + main + footer())


def photo(src, alt, w, h, caption=None):
    fig = f'<figure class="bleed"><img src="{src}" alt="{alt}" width="{w}" height="{h}">'
    if caption:
        fig += f'<figcaption class="caption">{caption}</figcaption>'
    return fig + "</figure>"


HOME_FAQ = [
    ("Does Greenleaf offer a guarantee?", "If you are unsatisfied with the results, or a problem remains, Greenleaf will return at no additional charge and keep working until you are satisfied or the problem is solved. Weed control includes a six-month warranty. Termite treatments include a one-year warranty or ongoing coverage through the renewal program."),
    ("Can I get same-day service?", "Yes. Call before noon at 623-399-9970 and a technician can treat your home that same day."),
    ("Are the products safe for family and pets?", "Greenleaf uses family-friendly and environmentally friendly methods. Technicians are state-licensed and trained to apply products according to the label. When used as directed, the products are not meant to affect people, pets, or plants."),
    ("Will I still see pests after the first visit?", "The first service is meant to flush out pests that are already there. Counts drop after that visit, and a residual keeps working for weeks. An occasional sighting can still happen, which is why regular follow-up visits maintain the exterior barrier."),
]

PEST_FAQ = [
    ("What pests does Greenleaf treat?", "Spiders, ants, beetles, roaches, silverfish, grasshoppers, fire ants, ticks, scorpions, and other pests common to the Arizona desert. Treatment is matched to the pest and how severe the problem is."),
    ("Can I get same-day pest control?", "Yes. Call before noon and a technician can treat your home that same day."),
    ("What if pests show up between visits?", "Greenleaf will come back and treat the problem at no additional charge. Plans are built around year-round protection, so an off-schedule visit is not an extra bill."),
    ("What does a visit include?", "A technician inspects inside and outside as needed, treats the exterior with the tools the home calls for, uses insecticides and monitoring stations inside when needed, and leaves recommendations plus a written recap."),
]

TERMITE_FAQ = [
    ("How quickly can I get a termite quote?", "Greenleaf can usually give an accurate quote within minutes of your call, and offers a free inspection if you are not sure what you are dealing with or want a second opinion."),
    ("Can I get same-day termite service?", "Yes, if you call before noon."),
    ("Is termite treatment covered by a warranty?", "Treatments include a standard one-year warranty or ongoing coverage through the warranty renewal program. If you are not satisfied, Greenleaf returns and re-treats at no charge."),
    ("What happens at an annual renewal inspection?", "The technician inspects the exterior, interior, and previously treated areas. If activity is found, they perform a spot treatment rather than waiting for the next scheduled visit."),
]

RODENT_FAQ = [
    ("Can I get same-day rodent control?", "Yes. Call before noon and a local technician can come out that same day."),
    ("What does rodent service include?", "Inspection of entry points and activity, tamper-resistant bait stations and traps where they fit the situation, return visits to check traps and refill stations, a final inspection, and additional treatment at no extra charge if rodents return while the work is under warranty."),
    ("What are signs of rodents?", "Bite marks on food packaging, damage or smells in hard-to-reach places, droppings or urine, tracks near stored food, and nests made of shredded paper or cardboard."),
]

WEED_FAQ = [
    ("Do you treat rock landscaping, or just grass?", "Both. Most Arizona yards include a lot of rock, so every visit treats rock areas along with grass."),
    ("How long does weed control last?", "Each treatment includes a six-month warranty. Pre-emergent and post-emergent herbicides go down on that same six-month cycle."),
    ("Can I get same-day weed service?", "Yes. Call the office before noon and spraying can start the same day."),
]


def home():
    ld = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"LocalBusiness","name":"Greenleaf Pest Control","telephone":"+1-623-399-9970","url":"https://www.greenleafpc.com/","foundingDate":"2003","address":{"@type":"PostalAddress","streetAddress":"31 W Lone Cactus Rd #5","addressLocality":"Phoenix","addressRegion":"AZ","postalCode":"85027","addressCountry":"US"},"openingHours":"Mo-Sa 08:00-17:00","areaServed":"Phoenix metropolitan area, Arizona"}
</script>"""
    main = f"""<main id="main">
  <section class="stage">
    <div class="stage-copy">
      <p class="kicker">Phoenix metro · Since 2003</p>
      <h1>Pest control for Phoenix homes.</h1>
      <p>Same-day service if you call before noon. In-house, state-licensed technicians. Family-friendly methods and a 100% satisfaction guarantee.</p>
      <div class="actions">
        <a class="btn btn-on-dark" href="{TEL}">Call {PHONE}</a>
        <a class="btn btn-ghost-light" href="/contact.html">Request a visit</a>
      </div>
    </div>
    <figure class="stage-photo">
      <img src="/images/desert-truck.jpg" alt="Greenleaf Toyota Tacoma on a desert road, branded for pests, termites, and weeds" width="1920" height="1280">
    </figure>
  </section>
  <ul class="factbar">
    <li><strong>Same day</strong><span>Call before noon</span></li>
    <li><strong>Guaranteed</strong><span>Free re-treats between visits</span></li>
    <li><strong>In-house</strong><span>Never subcontracted</span></li>
    <li><strong>#8238</strong><span>Arizona license</span></li>
  </ul>
  <section class="band">
    <div class="wrap-wide">
      <div class="section-head row">
        <h2>Four services. One crew.</h2>
        <a class="text-link" href="/services/">All services</a>
      </div>
      <div class="svc-grid">
        <a class="svc" href="/services/pest-control.html">
          <img src="/images/spray-foundation.jpg" alt="Technician spraying the base of a stucco wall beside desert landscaping" width="1080" height="1350">
          <span><strong>Pest control</strong><small>Scorpions, spiders, ants, roaches.</small></span>
        </a>
        <a class="svc" href="/services/termite-control.html">
          <img src="/images/termite-trench.jpg" alt="Technician treating a trench along a home’s foundation" width="1080" height="1350">
          <span><strong>Termite control</strong><small>Liquid treatment, warranty, WDI reports.</small></span>
        </a>
        <a class="svc" href="/services/rodent-control.html">
          <img src="/images/tech-walk.jpg" alt="Greenleaf technician walking a side yard with a hand sprayer" width="1080" height="1350">
          <span><strong>Rodent control</strong><small>Inspection, stations, and follow-up.</small></span>
        </a>
        <a class="svc" href="/services/weed-control.html">
          <img src="/images/weed-spreader.jpg" alt="Technician spreading treatment around desert plants and rock" width="1080" height="1350">
          <span><strong>Weed control</strong><small>Rock yards, every six months.</small></span>
        </a>
      </div>
    </div>
  </section>
  <section class="visit">
    <div class="wrap-wide">
      <h2>What a visit looks like</h2>
      <ol class="steps">
        <li><strong>Arrival</strong><p>A branded truck. A 30- or 60-minute call ahead if you ask for one.</p></li>
        <li><strong>Inspection</strong><p>Inside and out: activity, entry points, and what is inviting pests.</p></li>
        <li><strong>Exterior</strong><p>Power sprayers and the tools the property actually needs.</p></li>
        <li><strong>Interior</strong><p>Insecticides and monitoring stations where they belong.</p></li>
        <li><strong>Recap</strong><p>What was done, and what to change, before the technician leaves.</p></li>
      </ol>
    </div>
  </section>
  <section class="closer">
    <figure>
      <img src="/images/tacoma-desert.jpg" alt="Greenleaf Toyota Tacoma parked on open desert ground under a gray sky" width="1920" height="1280">
    </figure>
    <div class="closer-copy">
      <p class="kicker">The Greenleaf Tacoma</p>
      <h2>Call before noon. We can be there today.</h2>
      <p>Pests, termites, and weeds on one truck. License #8238. {ADDRESS}.</p>
      <div class="actions">
        <a class="btn btn-on-dark" href="{TEL}">Call {PHONE}</a>
        <a class="btn btn-ghost-light" href="/offers.html">Current offers</a>
      </div>
    </div>
  </section>
  <section class="band">
    <div class="wrap-wide">
      <div class="section-head">
        <h2>On the job</h2>
      </div>
      <div class="photo-row">
        <figure>
          <img src="/images/garage-treatment.jpg" alt="Technician spraying along a garage door at a tile-roof home" width="1080" height="1350">
          <figcaption>Garage perimeter</figcaption>
        </figure>
        <figure>
          <img src="/images/paver-spray.jpg" alt="Technician spraying shrubs along a paver walkway" width="1080" height="1350">
          <figcaption>Walkway and shrubs</figcaption>
        </figure>
        <figure>
          <img src="/images/bougainvillea.jpg" alt="Technician spraying a bougainvillea beside rock landscaping" width="1080" height="1350">
          <figcaption>Rock and plant beds</figcaption>
        </figure>
      </div>
    </div>
  </section>
  <section class="band band-tight">
    <div class="wrap-wide review-layout">
      <div class="rating">
        <p class="rating-num">4.8</p>
        <p>From 18,092 Google reviews, as published on the current site.</p>
        <a class="text-link" href="https://maps.google.com/maps?cid=334778117748219441">Read them on Google</a>
      </div>
      <div class="reviews">
        <blockquote class="review"><p>“Technician was very courteous and friendly. Hope to get him again! Great job!!”</p><footer>Jeff Jacobi · Mesa office</footer></blockquote>
        <blockquote class="review"><p>“Their product is very effective! We rarely see any pests of any kind.”</p><footer>Moriah Rickert · Surprise office</footer></blockquote>
        <blockquote class="review"><p>“Friendly personality and efficient service… all that we can expect.”</p><footer>Allan Ronneseth · Phoenix, Lone Cactus Rd office</footer></blockquote>
        <blockquote class="review"><p>“Using pest services for 18 months, very happy to report I have no pests!”</p><footer>Lynn Tuttle</footer></blockquote>
      </div>
    </div>
  </section>
  <section class="band">
    <div class="wrap">
      <div class="section-head">
        <h2>Maricopa County since 2003</h2>
        <p>Greenleaf serves the Phoenix metro, including the communities below. <a href="/areas.html">See the full list</a>.</p>
      </div>
      <div class="city-groups">
        <div><h3>West Valley</h3><ul>{"".join(f"<li>{c}</li>" for c in SURPRISE)}</ul></div>
        <div><h3>East Valley</h3><ul>{"".join(f"<li>{c}</li>" for c in MESA)}</ul></div>
        <div><h3>Phoenix</h3><ul>{"".join(f"<li>{c}</li>" for c in PHOENIX[:8])}</ul></div>
      </div>
    </div>
  </section>
  <section class="band">
    <div class="wrap">
      <div class="section-head">
        <h2>Straight answers</h2>
      </div>
      {faq_block(HOME_FAQ)}
      <p style="margin-top:20px"><a class="text-link" href="/faq.html">All frequently asked questions</a></p>
    </div>
  </section>
  <section class="closer closer-end">
    <div class="closer-copy">
      <p class="kicker">Through December 31, 2026</p>
      <h2>50% off the first pest invoice.</h2>
      <p>Plus a free same-day termite quote, 20% off the first weed treatment, and military pricing. License #8238.</p>
      <div class="actions">
        <a class="btn btn-on-dark" href="/offers.html">See the offers</a>
        <a class="btn btn-ghost-light" href="{TEL}">Call {PHONE}</a>
      </div>
    </div>
  </section>
</main>
"""
    page("index.html", "Pest Control in Phoenix, AZ | Greenleaf Pest Control", "Family-friendly pest, termite, rodent, and weed control across the Phoenix metro. Same-day service if you call before noon. License #8238.", "home", main, ld)


def services_index():
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("/services/", "Services")])}
      <h1>Pest, termite, rodent, and weed control.</h1>
      <p class="lede">One licensed crew for the house and the yard. Same-day visits if you call before noon.</p>
    </div>
  </header>
  <section class="band band-tight">
    <div class="wrap-wide svc-grid">
      <a class="svc" href="/services/pest-control.html">
        <img src="/images/spray-foundation.jpg" alt="Technician spraying a foundation wall" width="1080" height="1350">
        <span><strong>Pest control</strong><small>50% off the first invoice through December 31, 2026.</small></span>
      </a>
      <a class="svc" href="/services/termite-control.html">
        <img src="/images/termite-trench.jpg" alt="Termite trench treatment along stucco" width="1080" height="1350">
        <span><strong>Termite control</strong><small>Liquid treatment, renewals, and a warranty.</small></span>
      </a>
      <a class="svc" href="/services/weed-control.html">
        <img src="/images/bougainvillea.jpg" alt="Technician treating plants and rock" width="1080" height="1350">
        <span><strong>Weed control</strong><small>20% off the first weed invoice through December 31, 2026.</small></span>
      </a>
      <a class="svc" href="/services/rodent-control.html">
        <img src="/images/tech-walk.jpg" alt="Technician with a hand sprayer on a garden path" width="1080" height="1350">
        <span><strong>Rodent control</strong><small>Inspection, baiting, trapping, and a guarantee.</small></span>
      </a>
    </div>
  </section>
</main>"""
    page("services/index.html", "Pest, Termite, Rodent, and Weed Control | Greenleaf", "Greenleaf Pest Control services in the Phoenix metro: general pests, termites, rodents, and weeds, with same-day visits if you call before noon.", "services", main)


def service(rel, current, title, description, h1, eyebrow, lede, image, alt, sections_html, faqs):
    main = f"""<main id="main">
  <header class="intro-split">
    <div class="intro-copy">
      {crumbs([("/services/", "Services"), ("", h1)])}
      <p class="kicker on-light">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      <div class="actions">
        <a class="btn btn-primary" href="{TEL}">Call {PHONE}</a>
        <a class="btn btn-ghost" href="/contact.html">Request this service</a>
      </div>
    </div>
    <figure class="intro-photo">
      <img src="{image}" alt="{alt}" width="1080" height="1350">
    </figure>
  </header>
  <section class="band">
    <div class="wrap prose">
      {sections_html}
      <h2>Questions about this service</h2>
      {faq_block(faqs)}
    </div>
  </section>
</main>"""
    page(rel, title, description, current, main)


def about():
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("", "About")])}
      <h1>Locally owned in Arizona since 2003.</h1>
      <p class="lede">Effective work, honesty, and care for the people who live with the result. Homeowners and businesses across the Phoenix metro.</p>
    </div>
  </header>
  <figure class="plate"><img src="/images/fleet-sunset.jpg" alt="Greenleaf technicians gathered by a row of branded trucks at sunset" width="1920" height="1080"></figure>
  <section class="band">
    <div class="wrap split">
      <div class="copy prose">
        <h2>Built for desert pests</h2>
        <p>Arizona pests are not generic, and the treatments are not either. Scorpions, termites, weeds, and bed bugs all behave differently in this climate. The team treats the pest in front of them.</p>
        <p>Greenleaf is locally owned. The North Phoenix office is at {ADDRESS}. Published reviews also name Surprise and Mesa offices. Those locations have no street address on the current site.</p>
      </div>
      <img class="portrait" src="/images/tech-walk.jpg" alt="Technician in a Greenleaf shirt walking a landscaped path" width="1080" height="1350">
    </div>
  </section>
  <section class="band">
    <div class="wrap">
      <div class="section-head">
        <h2>Credentials the company actually holds</h2>
        <p>Credibility is treated as something to earn. These are the certifications and memberships listed on the current about page.</p>
      </div>
      <ul class="check-list">
        <li>BBB Accredited Business</li>
        <li>GreenPro Certified</li>
        <li>QualityPro Certified</li>
        <li>NPMA member (National Pest Management Association)</li>
        <li>Certified Sentricon Specialist</li>
        <li>Arizona license #8238</li>
      </ul>
    </div>
  </section>
  <section class="band">
    <div class="wrap prose">
      <h2>What customers say they stay for</h2>
      <ul class="check-list">
        <li>Effective solutions: fast, targeted treatments that work.</li>
        <li>Professional technicians who explain what they are doing and why.</li>
        <li>On-time arrivals and follow-through.</li>
        <li>Treatments tailored to the home, the concern, and the property.</li>
        <li>Clear explanations, no surprises, and practical prevention advice.</li>
        <li>Family- and pet-friendly products whenever possible.</li>
        <li>The same standard on every visit, not only the first one.</li>
      </ul>
      <h2>Trained in-house, not subcontracted</h2>
      <p>Every inspection, treatment, and follow-up is handled by Greenleaf technicians. Training goes past the minimum: continuing education, monthly workshops on pest biology and eco-friendly practice, performance reviews, state licensing, background checks, and support for advanced certifications in pest, termite, and weed control.</p>
      <h2>The guarantee</h2>
      <p>Customer service is a priority, and so is a friendly visit. Technicians are state-licensed and trained. Greenleaf does not stop until you are satisfied. If the result is not right, they come back.</p>
    </div>
  </section>
</main>"""
    page("about.html", "About Greenleaf Pest Control | Phoenix, AZ", "Locally owned since 2003. In-house, state-licensed technicians. QualityPro, GreenPro, NPMA, and BBB accredited. North Phoenix office on Lone Cactus Road.", "about", main)


def areas():
    def col(title, cities):
        return f"<div><h2>{title}</h2><ul>{''.join(f'<li>{c}</li>' for c in cities)}</ul></div>"
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("", "Service areas")])}
      <h1>Where we work around Phoenix.</h1>
      <p class="lede">Pest control in Maricopa County since 2003. These are the communities named on the current site.</p>
    </div>
  </header>
  <figure class="plate"><img src="/images/desert-pool.jpg" alt="Desert hillside home with a pool, saguaros, and a treatment hose on the patio" width="1800" height="1350"></figure>
  <section class="band">
    <div class="wrap city-groups">
      {col("Surprise and the West Valley", SURPRISE)}
      {col("Mesa and the East Valley", MESA)}
      {col("Phoenix and the north", PHOENIX)}
    </div>
  </section>
  <section class="band">
    <div class="wrap prose">
      <h2>North Phoenix office</h2>
      <p>{ADDRESS}<br>{HOURS}<br><a href="{TEL}">{PHONE}</a></p>
      <p>If you are in one of these communities and want a visit today, call before noon.</p>
    </div>
  </section>
</main>"""
    page("areas.html", "Pest Control Service Areas | Phoenix Metro | Greenleaf", "Greenleaf serves Phoenix, Surprise, Mesa, Scottsdale, Chandler, Gilbert, Peoria, Glendale, and the rest of the listed Maricopa County communities.", "areas", main)


def contact():
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("", "Contact")])}
      <h1>How can we help you today?</h1>
      <p class="lede">Questions, or a visit to schedule: call {PHONE}, or use the form. If you need someone today, call before noon. This mockup does not send the form anywhere.</p>
    </div>
  </header>
  <section class="band">
    <div class="wrap contact-grid">
      <form id="contact-form" action="#" method="post">
        <div class="fields">
          <label>First name<input name="first_name" autocomplete="given-name" required></label>
          <label>Last name<input name="last_name" autocomplete="family-name" required></label>
          <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
          <label>Email<input name="email" type="email" autocomplete="email" required></label>
          <label class="full">Service address<input name="address" autocomplete="street-address" required></label>
          <label>City<input name="city" autocomplete="address-level2" required></label>
          <label>ZIP<input name="postal_code" autocomplete="postal-code" inputmode="numeric" required></label>
          <label class="full">What do you need?
            <select name="service">
              <option>Not sure yet</option>
              <option>Pest control</option>
              <option>Termite control</option>
              <option>Rodent control</option>
              <option>Weed control</option>
            </select>
          </label>
          <label class="full">Comments<textarea name="comment"></textarea></label>
        </div>
        <label class="consent"><input type="checkbox" required> <span>By submitting, you agree to the <a href="https://www.greenleafpc.com/privacy-policy">privacy policy</a> on the current site.</span></label>
        <p class="form-note">Design mockup. Nothing you type is sent, stored, or shared.</p>
        <button class="btn btn-primary" type="submit">Get started today</button>
      </form>
      <div id="form-success" class="form-success" hidden tabindex="-1">
        <h2>This is a design mockup.</h2>
        <p>Your note stayed in the browser. Nothing was sent. For a real visit, call <a href="{TEL}">{PHONE}</a>.</p>
      </div>
      <aside class="side-card card">
        <h2>Call the office</h2>
        <p><a href="{TEL}">{PHONE}</a></p>
        <p>{ADDRESS}</p>
        <p>{HOURS}</p>
        <p>License #8238. Same-day service when you call before noon.</p>
        <p><a href="/offers.html">Current special offers</a></p>
      </aside>
    </div>
  </section>
</main>"""
    page("contact.html", "Contact Greenleaf Pest Control | Phoenix, AZ", "Call Greenleaf Pest Control at 623-399-9970. North Phoenix office: 31 W Lone Cactus Rd #5, Phoenix, AZ 85027. Open Monday–Saturday, 8 AM–5 PM.", "contact", main)


def offers():
    cards = [
        ("50% off", "First pest invoice", "Enjoy a 50% discount with your first pest control treatment invoice."),
        ("Free", "Same-day termite quote", "Call today for a free same-day termite quote."),
        ("50% off", "First scorpion invoice", "Enjoy a 50% discount with your first scorpion control treatment invoice."),
        ("20% off", "Initial weed treatment", "Enjoy a 20% discount with your first weed control treatment invoice."),
        ("$1 service", "Initial pest service, military", "$1 initial pest control service for active military personnel and veterans."),
        ("30% off", "First weed treatment, military", "30% off the initial weed-control invoice for active military personnel and veterans."),
    ]
    grid = "\n".join(
        f'<article class="offer"><p class="deal">{deal}</p><h2>{name}</h2><p>{body}</p><p class="fine">License #8238 · Through December 31, 2026</p></article>'
        for deal, name, body in cards
    )
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("", "Special offers")])}
      <h1>Offers through December 31, 2026.</h1>
      <p class="lede">The offers currently published on greenleafpc.com. License #8238.</p>
      <div class="actions"><a class="btn btn-primary" href="{TEL}">Call {PHONE}</a></div>
    </div>
  </header>
  <section class="band">
    <div class="wrap offer-grid">
      {grid}
    </div>
  </section>
</main>"""
    page("offers.html", "Special Offers | Greenleaf Pest Control", "Current Greenleaf offers through December 31, 2026: 50% off the first pest invoice, a free same-day termite quote, weed discounts, and military pricing. License #8238.", "offers", main)


def faq():
    general = [
        ("Does Greenleaf Pest Control offer a guarantee?", "If you are unsatisfied with the results, or a problem remains, Greenleaf returns at no charge and keeps working until you are satisfied or the problem is solved. Weed control includes a six-month warranty. Termite control includes a one- to five-year warranty, described on the termite page as a one-year warranty or continual coverage through the renewal program."),
        ("Are the materials harmful to my family and pets?", "Greenleaf uses family-friendly and environmentally friendly methods. Technicians are state-licensed and trained to follow the label. Used as directed, the products are not meant to affect people, pets, or plants. The company also notes the health risk of leaving pests untreated, including links between cockroaches and asthma, and fleas and ticks around pets."),
        ("If it rains, will outside treatment wash away?", "Once a liquid residual has dried, the solvents and emulsifiers evaporate. What remains adheres to the surface and is resistant to rain."),
        ("Will I still see pests after the initial service?", "Seeing one pest often means the population is already large. The first visit flushes out what is there. Dead pests shortly after application are a sign the product is working, and that can continue for several weeks. After the original infestation drops, pests still look for food and water, so an occasional sighting is why follow-up visits maintain the barrier."),
        ("How do I know if I have flying ants or termites?", "Both produce winged reproductives. Termite swarmers have wings that are all the same size. Ants have hind wings much smaller than the front wings. Collect a few and a certified applicator can identify them on the visit."),
        ("What should I do about ants in the kitchen?", "Identify the ant before choosing a bait. Some species take baits and some do not. The reliable path is following them to the colony and treating the colony. Greenleaf does that identification as part of service."),
        ("How do I find out what the infestation is?", "Call and ask, or start service. The visit includes an inspection, identification, and a recommendation."),
        ("What can I do to help prevent pests?", "After the inspection, the technician may suggest changes: trim bushes off the house, seal cracks around windows and doors, and correct other conditions that invite pests."),
        ("What should I look for in a pest control company?", "Which services are offered, how they are performed, which products are used, what guarantee exists, and whether employees are state-certified and trained. Check the state licensing board. Do not decide on price or name recognition alone."),
        ("Why hire a professional instead of doing it myself?", "Results depend on identifying the species and treating according to its biology, and on handling materials correctly. That is the training a licensed operator is there for."),
    ]
    blocks = [("Questions about our services", general), ("Pest control", PEST_FAQ), ("Termite control", TERMITE_FAQ), ("Rodent control", RODENT_FAQ), ("Weed control", WEED_FAQ)]
    body = []
    entities = []
    for heading, pairs in blocks:
        body.append(f"<h2>{heading}</h2>{faq_block(pairs, open_first=False)}")
        for q, a in pairs:
            entities.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    import json
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities}) + "</script>"
    main = f"""<main id="main">
  <header class="page-intro">
    <div class="wrap">
      {crumbs([("/about.html", "About"), ("", "FAQ")])}
      <h1>Questions customers actually ask.</h1>
      <p class="lede">Answers from Greenleaf’s published FAQ and service pages.</p>
    </div>
  </header>
  <section class="band">
    <div class="wrap prose">
      {''.join(body)}
    </div>
  </section>
</main>"""
    page("faq.html", "Pest Control FAQ | Greenleaf Pest Control", "Answers about Greenleaf’s guarantee, pet-safe products, rain, same-day service, termites versus flying ants, and what a visit includes in the Phoenix metro.", "faq", main, ld)


def sitemap():
    urls = ["/", "/services/", "/services/pest-control.html", "/services/termite-control.html", "/services/rodent-control.html", "/services/weed-control.html", "/about.html", "/areas.html", "/contact.html", "/offers.html", "/faq.html"]
    body = "\n".join(f"  <url><loc>https://www.greenleafpc.com{u}</loc></url>" for u in urls)
    # Mockup should not advertise itself as the canonical production URLs in a live sitemap
    # that could be crawled. The file documents the page set for the team and uses paths only.
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
""" + "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml)
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow:\n")


if __name__ == "__main__":
    home()
    services_index()
    service(
        "services/pest-control.html", "pest",
        "Pest Control in Arizona | Greenleaf Pest Control",
        "Year-round pest control in the Phoenix metro for scorpions, spiders, ants, roaches, and more. Same-day visits if you call before noon. 100% satisfaction guarantee.",
        "Pest control in Arizona", "General pests",
        "Phoenix heat means pests stay active, and so does Greenleaf. State-licensed technicians, QualityPro and GreenPro certified, with a customer-first office behind them.",
        "/images/spray-foundation.jpg", "Technician spraying the foundation of a stucco home",
        """<h2>Pests this service covers</h2>
<ul class="check-list"><li>Spiders</li><li>Ants and fire ants</li><li>Beetles</li><li>Roaches</li><li>Silverfish</li><li>Grasshoppers</li><li>Ticks</li><li>Scorpions</li></ul>
<p>Treatment is chosen for the pest and how bad the infestation is. It is not one spray for every house.</p>
<h2>What you can count on</h2>
<ul class="check-list"><li>Exceptional customer service</li><li>Highly trained service professionals</li><li>Open and honest communication</li><li>Eco-friendly practices</li><li>Warrantied treatments</li><li>Quality that stays consistent from visit to visit</li></ul>
<h2>What a pest visit includes</h2>
<ol>
<li>A technician arrives in a branded vehicle, with a 30- or 60-minute call ahead if you request it.</li>
<li>Interior and exterior inspection for activity, entry points, and conditions that help pests.</li>
<li>Exterior treatment with power sprayers, insecticides, and other tools based on what the property needs.</li>
<li>Inside, insecticides and monitoring stations as needed.</li>
<li>Recommendations and a detailed recap. If you are not happy, they come back and re-treat at no charge.</li>
</ol>
<p>Greenleaf is locally owned and has served the West Valley since 2003, including the desert species that live here.</p>""",
        PEST_FAQ,
    )
    service(
        "services/termite-control.html", "termite",
        "Termite Control in Phoenix | Greenleaf Pest Control",
        "Same-day termite quotes and treatment in Phoenix. Liquid termiticide, in-wall foaming when needed, renewals, and a warranty. Free inspections. License #8238.",
        "Termite control in Phoenix", "Termites",
        "Termites are unsettling. Greenleaf treats the home like its own and knows the termites in this area. Call for a look today.",
        "/images/termite-trench.jpg", "Technician applying termite treatment in a trench along a foundation",
        """<h2>What the termite service includes</h2>
<ul class="check-list"><li>Treatment</li><li>Renewals</li><li>Warranty programs</li><li>Wood-destroying insect reports</li></ul>
<h2>Free quotes and inspections</h2>
<p>An accurate quote is usually ready within minutes of the call. Inspections are free if you are not sure what you have or you want a second opinion.</p>
<h2>What a treatment visit includes</h2>
<ol>
<li>Arrival in a branded vehicle, with a call ahead if you want one.</li>
<li>Inspection of the exterior, interior, foundation, walls, and wood.</li>
<li>Preparation of the termiticide and the foundation.</li>
<li>Application, plus in-wall foaming where it is needed.</li>
<li>Trenches filled, drilled holes sealed, debris cleaned up.</li>
<li>Recommendations and a full recap.</li>
</ol>
<h2>Why liquid treatment</h2>
<p>Greenleaf uses liquid termite treatments because they have worked here: exterior and interior liquid, with in-wall foaming when the structure needs it.</p>
<h2>Warranty and renewals</h2>
<p>Treatments include a standard one-year warranty or continual coverage through the warranty program. If you are not satisfied, Greenleaf re-treats at no charge. Each renewal year includes an inspection of the exterior, interior, and previously treated areas, with a spot treatment if anything is found.</p>""",
        TERMITE_FAQ,
    )
    service(
        "services/rodent-control.html", "rodent",
        "Rodent Control in Phoenix | Greenleaf Pest Control",
        "Same-day rodent control in Phoenix if you call before noon. Inspection, tamper-resistant stations, traps, and follow-up until activity is gone. Since 2003.",
        "Rodent control in Phoenix", "Rodents",
        "Rats and mice go for the kitchen, chew wiring, and can be a fire risk. Insurers have tied rodent wire damage to a large share of house fires. Getting them out is part of keeping the house safe.",
        "/images/tech-walk.jpg", "Greenleaf technician carrying treatment equipment through a yard",
        """<h2>What rodent service includes</h2>
<ul class="check-list"><li>Thorough inspections</li><li>Baiting and trapping</li><li>Environmentally responsible practices</li><li>Interior and exterior treatment</li><li>A satisfaction guarantee</li></ul>
<p>Greenleaf has handled rodent work in Phoenix since 2003. Same-day service is available if you call before noon.</p>
<h2>What a rodent visit includes</h2>
<ol>
<li>Arrival in a branded vehicle, with a call ahead if you request it.</li>
<li>Interior and exterior inspection for entry points and activity.</li>
<li>Tamper-resistant bait stations and traps, chosen for the situation.</li>
<li>Return visits to check traps, refill stations, and adjust the plan.</li>
<li>A final inspection to confirm activity is gone.</li>
<li>More treatment at no extra charge if rodents return while the work is under warranty.</li>
</ol>
<h2>Safety around pets, children, and wildlife</h2>
<p>The goal is to bring the population down with the method that fits, and to keep pets, children, and other animals out of it. Stations are tamper-resistant. Traps are placed carefully. Ask about the method when you call.</p>
<h2>Signs worth noticing</h2>
<ul class="check-list"><li>Bite marks or scratches on food packaging</li><li>Damage or smells in places that are hard to reach</li><li>Droppings or urine</li><li>Tracks, especially near stored food</li><li>Nests of shredded paper or cardboard</li></ul>""",
        RODENT_FAQ,
    )
    service(
        "services/weed-control.html", "weed",
        "Weed Control in Phoenix | Greenleaf Pest Control",
        "Weed prevention and spray service in Phoenix. Pre- and post-emergent herbicides every six months, including rock landscaping, with a six-month warranty.",
        "Weed control in Phoenix", "Weeds",
        "Greenleaf uses pre-emergent and post-emergent herbicides through the year, timed to the weather. Add it to pest control and the rock areas of the yard are part of the same visit.",
        "/images/weed-spreader.jpg", "Technician applying weed treatment around rock and plants",
        """<h2>What weed service includes</h2>
<ul class="check-list"><li>Pre- and post-emergent treatment</li><li>Eco-friendly practices</li><li>A six-month warranty</li><li>Consistent application</li><li>Treatment of rocky areas</li></ul>
<p>The company has been local since 2003. Technicians are trained to apply the product with care so the family stays safe while the yard is defended.</p>
<h2>How a weed plan works</h2>
<ul class="check-list"><li>The yard is inspected so the plan matches the problem.</li><li>A customized plan is recommended and treatment can be scheduled right away.</li><li>Pre- and post-emergent weed killer is applied with a power sprayer every six months.</li><li>Rock areas are treated. Most Arizona yards are more rock than lawn.</li><li>A six-month warranty stands behind the work.</li></ul>
<p>Same-day service is available. Call before noon.</p>""",
        WEED_FAQ,
    )
    about()
    areas()
    contact()
    offers()
    faq()
    sitemap()
