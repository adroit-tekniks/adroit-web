#!/usr/bin/env python3
"""Generates the static HTML pages for the Adroit Tekniks site into the repo."""
import html, os, sys

OUT = sys.argv[1]
COMPANY = "Adroit Tekniks Limited"
PHONE_DISPLAY = "0803 474 1797"
PHONE_TEL = "+2348034741797"
WA = "https://wa.me/2348034741797"
EMAIL = "kolaad@gmail.com"
SITE = "https://adroit-web.vercel.app"

NAV = [
    ("index.html", "Home"),
    ("tonba-solar-freezer.html", "TONBA Freezer"),
    ("inverters.html", "Inverters"),
    ("solar-charge-controllers.html", "Charge Controllers"),
    ("food-production-equipment.html", "Food Equipment"),
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2S21.8 6.6 21.8 12 17.4 21.8 12 21.8zM12 0C5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12S18.6 0 12 0z"/></svg>')

BRAND_MARK = ('<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#1d1d1f"/>'
              '<circle cx="46" cy="18" r="7" fill="#f5a623"/><path d="M14 50 L30 14 L46 50 M20 38 H40" stroke="#fff" '
              'stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')


def e(s):
    return html.escape(s, quote=True)


def ph(label, cls=""):
    """Grey photo placeholder. Replace with <img class="photo" src="images/..." alt="...">."""
    return f'<div class="ph {cls}" role="img" aria-label="Photo coming soon: {e(label)}">Photo: {e(label)}</div>'


TONBA_VIDEO = ('<video class="photo video" autoplay muted loop playsinline preload="metadata" '
               'poster="images/tonba-freezer.jpg" width="1086" height="992" '
               'aria-label="TONBA Solar Freezer, front view with its control panel">'
               '<source src="images/tonba-freezer.mp4" type="video/mp4">'
               '<img class="photo" src="images/tonba-freezer.jpg" alt="TONBA Solar Freezer, front view" width="1086" height="992">'
               '</video>')


def img(src, alt, w, h):
    return f'<img class="photo" src="{e(src)}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'


def tbc(v):
    return '<span class="tbc">To be confirmed</span>' if v is None else e(v)


def spec_table(rows):
    body = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{tbc(v)}</td></tr>" for k, v in rows)
    return f'<table class="specs"><tbody>{body}</tbody></table>'


def page(fname, title, desc, body):
    nav = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{e(t)}</a></li>' for h, t in NAV)
    foot_nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in NAV[1:])
    full_title = f"{title} | {COMPANY}" if fname != "index.html" else f"{COMPANY} | {title}"
    canonical = SITE + ("/" if fname == "index.html" else "/" + fname)
    doc = f"""<!DOCTYPE html>
<html lang="en-NG" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css">
<script src="script.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="nav-inner">
    <a class="brand" href="index.html" aria-label="{COMPANY} home">{BRAND_MARK}<span>ADROIT TEKNIKS</span></a>
    <button class="nav-toggle" type="button" aria-controls="nav-links" aria-expanded="false" aria-label="Open menu">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    </button>
    <ul class="nav-links" id="nav-links">{nav}</ul>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap foot">
    <div>&copy; <span id="year">2026</span> {COMPANY}. Designed and built in Nigeria.</div>
    <nav aria-label="Footer">{foot_nav}</nav>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_ICON}</a>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def cta(heading="Talk to us about your project.", sub="Send us a message on WhatsApp or by email and we will get back to you."):
    return f"""<section class="dark center">
  <div class="wrap reveal">
    <h2>{e(heading)}</h2>
    <p class="lead">{e(sub)}</p>
    <div class="actions">
      <a class="btn wa" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>
      <a class="btn ghost" href="mailto:{EMAIL}">Email us</a>
    </div>
  </div>
</section>"""


def product_page(fname, eyebrow, name, tagline, intro, features, specs, photo_label, cta_head, media=None):
    feats = "".join(f'<div class="feature"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in features)
    body = f"""<section class="hero">
  <div class="wrap reveal">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{e(name)}</h1>
    <p class="lead">{e(tagline)}</p>
    <div class="actions">
      <a class="btn" href="{WA}" target="_blank" rel="noopener">Ask for a price</a>
      <a class="btn ghost" href="#specs">See specifications</a>
    </div>
    <div class="media">{media or ph(photo_label)}</div>
  </div>
</section>
<section>
  <div class="wrap reveal">
    <h2 class="center">Why it works for you.</h2>
    <p class="lead center">{e(intro)}</p>
    <div class="features">{feats}</div>
  </div>
</section>
<section class="alt" id="specs">
  <div class="wrap reveal center">
    <h2>Specifications.</h2>
    {spec_table(specs)}
    <p class="note">Specifications marked "To be confirmed" will be published once final figures are available. Contact us for the latest details.</p>
  </div>
</section>
{cta(cta_head)}"""
    page(fname, name, f"{name} by {COMPANY}. {tagline}", body)


def main():
    # ---------------- Home ----------------
    tiles = [
        ("tonba-solar-freezer.html", "TONBA Solar Freezer", "Keeps food frozen on solar power.",
         img("images/tonba-freezer-square.jpg", "TONBA Solar Freezer", 800, 800)),
        ("inverters.html", "Inverters", "Steady power for homes and businesses.", "Adroit inverter"),
        ("solar-charge-controllers.html", "MPPT Solar Charge Controllers", "More energy from every solar panel.", "MPPT charge controller"),
        ("food-production-equipment.html", "Food-Production Equipment", "Machines and controllers for food businesses.", "Food-production equipment"),
    ]
    tile_html = "".join(
        f'<a class="tile reveal" href="{h}"><h3>{e(t)}</h3><p>{e(s)}</p><span class="link-more">Learn more</span>'
        f'{p if p.startswith("<") else ph(p, "square")}</a>'
        for h, t, s, p in tiles)
    home = f"""<section class="hero">
  <div class="wrap reveal">
    <p class="eyebrow">TONBA Solar Freezer</p>
    <h1>Cold. Powered by the sun.</h1>
    <p class="lead">A solar freezer designed and built in Nigeria, made to keep food frozen without waiting for grid power.</p>
    <div class="actions">
      <a class="btn" href="tonba-solar-freezer.html">Learn more</a>
      <a class="btn ghost" href="{WA}" target="_blank" rel="noopener">Ask for a price</a>
    </div>
    <div class="media">{TONBA_VIDEO}</div>
  </div>
</section>
<section class="alt">
  <div class="wrap">
    <div class="center reveal">
      <h2>Power electronics, made here.</h2>
      <p class="lead">We design the circuits, write the firmware and build the products ourselves.</p>
    </div>
    <div class="grid two">{tile_html}</div>
  </div>
</section>
<section class="dark">
  <div class="wrap reveal center">
    <h2>Engineered from the circuit up.</h2>
    <div class="features">
      <div class="feature"><h3>Designed in-house</h3><p>Our engineers design the hardware and write the control software for every product.</p></div>
      <div class="feature"><h3>Made for local conditions</h3><p>Built for unreliable grid supply, heat and the realities of everyday use in Nigeria.</p></div>
      <div class="feature"><h3>Support you can reach</h3><p>Talk to the people who built your product, by WhatsApp, phone or email.</p></div>
    </div>
  </div>
</section>
{cta()}"""
    page("index.html", "Solar freezers, inverters and power electronics",
         "Adroit Tekniks Limited designs and builds the TONBA Solar Freezer, inverters, MPPT solar charge controllers and food-production equipment in Nigeria.",
         home)

    # ---------------- Products ----------------
    product_page(
        "tonba-solar-freezer.html", "Solar refrigeration", "TONBA Solar Freezer",
        "Keeps food frozen on solar power, day after day.",
        "The TONBA Solar Freezer runs on 12 V DC and is charged mainly by solar, or by a mains adapter when needed.",
        [("Runs on 12 V DC", "Works from a battery system, so it keeps running when the grid is off."),
         ("Solar or mains charging", "Charge it from solar panels, or from a mains adapter when the sun is low."),
         ("Smart compressor control", "Our own controller adjusts the compressor speed to the cooling needed.")],
        [("System voltage", "12 V DC"),
         ("Charging", "Solar, or mains adapter"),
         ("Capacity (litres)", None),
         ("Lowest cabinet temperature", None),
         ("Recommended solar panel", None),
         ("Recommended battery", None),
         ("Energy use per day", None),
         ("Dimensions and weight", None),
         ("Warranty", None)],
        "TONBA Solar Freezer", "Ready to go solar for your cold storage?", media=TONBA_VIDEO)

    product_page(
        "inverters.html", "Power backup", "Inverters",
        "Steady power for homes, shops and offices when the grid fails.",
        "Our inverters are designed and built in-house to keep your appliances running from battery power.",
        [("Designed in-house", "We design the power stage and the control firmware ourselves."),
         ("Battery backup", "Keeps lights and appliances running through power cuts."),
         ("Local support", "Speak directly to the engineers who built your inverter.")],
        [("Power ratings", None), ("Battery voltage", None), ("Output voltage and waveform", None),
         ("Solar input", None), ("Protection features", None), ("Warranty", None)],
        "Adroit inverter", "Need a reliable inverter?")

    product_page(
        "solar-charge-controllers.html", "Solar charging", "MPPT Solar Charge Controllers",
        "Get more energy from every solar panel.",
        "An MPPT controller tracks the best operating point of your solar panels, so more of the sun's energy reaches your battery.",
        [("Maximum power point tracking", "Keeps the panels at their best working point as light and temperature change."),
         ("Protects your battery", "Controls charging so the battery is not overcharged."),
         ("Built in-house", "Hardware and firmware designed by our own engineers.")],
        [("Current ratings", None), ("Battery voltages supported", None), ("Maximum solar input voltage", None),
         ("Battery types supported", None), ("Display and protections", None), ("Warranty", None)],
        "MPPT solar charge controller", "Planning a solar system?")

    product_page(
        "food-production-equipment.html", "For food businesses", "Food-Production Equipment",
        "Machines and controllers that help food businesses produce more.",
        "We build equipment and electronic controllers for food production, designed to be easy to run and maintain.",
        [("Built for daily production", "Made for the long hours of a working food business."),
         ("Electronic control", "Our own controllers make machines simpler and safer to operate."),
         ("Maintained locally", "Made with parts that are easy to find and replace.")],
        [("Machines available", None), ("Capacity", None), ("Power supply", None),
         ("Controls and safety features", None), ("Warranty", None)],
        "Food-production equipment", "Tell us what you need to produce.")

    # ---------------- About ----------------
    about = f"""<section class="hero">
  <div class="wrap reveal">
    <p class="eyebrow">About us</p>
    <h1>Engineering for everyday power.</h1>
    <p class="lead">{COMPANY} designs and manufactures solar refrigeration, power electronics and control equipment in Nigeria.</p>
  </div>
</section>
<section>
  <div class="wrap split reveal">
    <div>
      <h2>From the circuit board to the finished product.</h2>
      <p class="muted">We work across the whole product: circuit design, control firmware, fabrication and final assembly. That means we understand every part of what we sell, and we can support it.</p>
      <p class="muted">Our products are made for real conditions: unreliable grid supply, high temperatures and customers who need equipment that keeps working.</p>
    </div>
    <div>{ph("Workshop or team photo", "tall")}</div>
  </div>
</section>
<section class="alt">
  <div class="wrap reveal center">
    <h2>What we make.</h2>
    <div class="features">
      <div class="feature"><h3>Solar refrigeration</h3><p>The TONBA Solar Freezer.</p></div>
      <div class="feature"><h3>Power electronics</h3><p>Inverters and MPPT solar charge controllers.</p></div>
      <div class="feature"><h3>Food-production equipment</h3><p>Machines and electronic controllers for food businesses.</p></div>
    </div>
  </div>
</section>
{cta()}"""
    page("about.html", "About us", f"About {COMPANY}: solar refrigeration, power electronics and control equipment designed and built in Nigeria.", about)

    # ---------------- Contact ----------------
    contact = f"""<section class="hero">
  <div class="wrap reveal">
    <p class="eyebrow">Contact</p>
    <h1>Let's talk.</h1>
    <p class="lead">Questions about a product, a price or your project? Reach us directly.</p>
  </div>
</section>
<section class="alt">
  <div class="wrap grid three reveal">
    <div class="contact-card"><h3>WhatsApp</h3><p>{PHONE_DISPLAY}</p><a class="btn wa" href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a></div>
    <div class="contact-card"><h3>Phone</h3><p>{PHONE_DISPLAY}</p><a class="btn" href="tel:{PHONE_TEL}">Call us</a></div>
    <div class="contact-card"><h3>Email</h3><p>{EMAIL}</p><a class="btn ghost" href="mailto:{EMAIL}">Send an email</a></div>
  </div>
</section>"""
    page("contact.html", "Contact us", f"Contact {COMPANY} by WhatsApp or phone on {PHONE_DISPLAY}, or by email at {EMAIL}.", contact)

    # ---------------- 404 ----------------
    nf = """<section class="hero">
  <div class="wrap reveal">
    <h1>Page not found.</h1>
    <p class="lead">The page you are looking for does not exist or has moved.</p>
    <div class="actions"><a class="btn" href="index.html">Go to the home page</a></div>
  </div>
</section>"""
    page("404.html", "Page not found", "Page not found.", nf)


if __name__ == "__main__":
    main()
