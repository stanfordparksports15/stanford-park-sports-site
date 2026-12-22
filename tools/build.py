#!/usr/bin/env python3
"""Generates the static Stanford Park Youth Sports pages (shared header/footer/icons)."""
import os
import re
from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(SITE, "assets/img")

# ---------------------------------------------------------------- icons
UI = {
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 22v-3a8 8 0 0 1 16 0v3"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "calendar-x": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m14 14-4 4M10 14l4 4"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
    "school": '<path d="M14 22v-4a2 2 0 1 0-4 0v4"/><path d="m18 10 4 2v8a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-8l4-2"/><path d="M18 5v17M6 5v17"/><path d="m4 6 8-4 8 4"/><circle cx="12" cy="9" r="2"/>',
    "sunrise": '<path d="M12 2v8M4.9 10.9l1.4 1.4M2 18h2M20 18h2M19.1 10.9l-1.4 1.4M22 22H2M8 6l4-4 4 4M16 18a4 4 0 0 0-8 0"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M6.3 17.7l-1.4 1.4M19.1 4.9l-1.4 1.4"/>',
    "backpack": '<path d="M4 10a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2Z"/><path d="M8 22v-6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v6M9 6V4a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/>',
    "tent": '<path d="M3.5 21 14 3M20.5 21 10 3M15.5 21 12 15l-3.5 6M2 21h20"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    "star": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
    "grad": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "external": '<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "clipboard": '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4M12 16h4M8 11h.01M8 16h.01"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
}
SPORT = {
    "basketball": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2v20"/><path d="M4.9 4.9c2.8 2.8 2.8 11.4 0 14.2M19.1 4.9c-2.8 2.8-2.8 11.4 0 14.2"/>',
    "soccer": '<circle cx="12" cy="12" r="10"/><path d="m12 7 4.2 3-1.6 5H9.4L7.8 10z"/><path d="M12 7V2.5M16.2 10l4.3-1.4M14.6 15l2.7 3.7M9.4 15l-2.7 3.7M7.8 10 3.5 8.6"/>',
    "volleyball": '<circle cx="12" cy="12" r="10"/><path d="M11.1 7.1a16.5 16.5 0 0 1 10.9 4"/><path d="M12 12a12.6 12.6 0 0 1-8.7 5"/><path d="M16.8 13.6a16.5 16.5 0 0 1-9 7.5"/><path d="M20.7 17a12.8 12.8 0 0 0-8.7-5 13.3 13.3 0 0 1 0-10"/><path d="M6.3 3.8a16.5 16.5 0 0 0 1.9 11.5"/>',
    "tennis": '<circle cx="12" cy="12" r="10"/><path d="M5 4.9a10 10 0 0 1 0 14.2M19 4.9a10 10 0 0 0 0 14.2"/>',
    "football": '<ellipse cx="12" cy="12" rx="10.5" ry="6" transform="rotate(-45 12 12)"/><path d="M8.5 15.5l7-7M9.6 12.6l1.8 1.8M11.1 11.1l1.8 1.8M12.6 9.6l1.8 1.8"/>',
    "cheer": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    "run": '<circle cx="12" cy="14" r="8"/><path d="M12 14l3-3M10 2h4M12 2v4M19 6l1.5-1.5"/>',
}


def icon(name, cls="", sw=2):
    paths = UI.get(name) or SPORT[name]
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{paths}</svg>')


ARROW = icon("arrow")
CUR = ' aria-current="page"'
OUTC = ' class="outline"'

# ---------------------------------------------------------------- images
_dims = {}


def dims(n):
    if n not in _dims:
        with Image.open(os.path.join(IMG, f"p{n}-1600.webp")) as im:
            _dims[n] = im.size
    return _dims[n]


def img(n, alt, sizes="(max-width: 960px) 100vw, 50vw", eager=False, cls="", extra=""):
    w, h = dims(n)
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="assets/img/p{n}-1600.webp" srcset="assets/img/p{n}-800.webp 800w, assets/img/p{n}-1600.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load} decoding="async"{extra}>')


# ---------------------------------------------------------------- data
DONORBOX_URL = "https://donorbox.org/stanford-park-sports-foundation"
DONATE_URL = "https://stanfordparksports.com/help-more-kids-play#payment"
EIN = "33-2148759"
SITE_URL = "https://www.stanfordparksports.com"
# Where the Wix registration pages live after the domain moves (Petr's free Wix URL, no trailing slash)
REG_BASE = "https://www.stanfordparksports.com"
EMAIL = "info@stanfordparksports.com"
PHONE_DISPLAY = "(650) 785-9029"
PHONE_TEL = "+16507859029"
ADDRESS = "825 Live Oak Ave, Unit E, Menlo Park, CA 94025"

NAV = [("about.html", "About"), ("programs.html", "Programs"),
       ("get-involved.html", "Get Involved"), ("donate.html", "Foundation"), ("contact.html", "Contact")]

SPORTS = [
    ("basketball", "Basketball", "Dribbling, passing and real game play on the court."),
    ("soccer", "Soccer", "Footwork, small-sided games and a whole lot of goals."),
    ("volleyball", "Volleyball", "Bumps, sets, serves and learning to talk as a team."),
    ("tennis", "Tennis", "Racquet skills, footwork and focus, one rally at a time."),
    ("football", "Flag Football", "Routes, throws and teamwork without the tackles."),
    ("cheer", "Cheerleading", "Chants, jumps and confidence in front of a crowd."),
    ("run", "Run Club", "Track and field basics and the joy of just running."),
]

FORMATS = [
    ("backpack", "After School", "Right after the final bell, on the school campus. Kids go straight from class to coach.", "After the bell"),
    ("clipboard", "Physical Education", "A done-for-you PE program with experienced coaches and age-based progressions.", "During the school day"),
    ("sun", "Recess", "Coach-led games during recess or lunch, so every break is an active one.", "Recess &amp; lunch"),
    ("sunrise", "Before School", "Get the wiggles out first thing, before the school day begins, on campus.", "Before the bell"),
    ("tent", "Camps", "Full or half-day camps over summer, winter and holiday breaks.", "Summer · Winter · Holiday"),
]

SCHOOLS = ["Synapse School", "YCIS", "Taft", "Silicon Valley International School", "Adelante", "St. Simon Parish School", "Hillbrook School",
           "Acton Academy", "Keys School", "Las Lomitas Elementary", "Phillips Brooks School", "Oak Knoll Elementary",
           "San Miguel Elementary", "Hoover Elementary", "La Entrada Middle School", "Garfield Elementary",
           "The Carey School", "Woodland School", "Herbert Hoover Elementary", "Vargas Elementary", "Barron Park",
           "Addison Elementary", "Henry Ford", "Lakeside", "Duveneck Elementary", "North Star Academy",
           "White Oaks", "Ponderosa", "Bowman", "Gabriela Mistral Elementary"]

LOGOS = [("01", "Taft Community School"), ("02", "Synapse School"), ("03", "Silicon Valley International School"),
         ("04", "Adelante Selby Spanish Immersion School"), ("05", "Bowman School"), ("06", "Saint Simon Parish School"),
         ("07", "Hillbrook School"), ("08", "YCIS"), ("09", "Acton Academy"), ("10", "Keys School"),
         ("11", "Ponderosa Elementary School"), ("12", "Las Lomitas Elementary"), ("13", "Phillips Brooks School"),
         ("14", "Oak Knoll School"), ("15", "San Miguel School"), ("16", "Hoover Community School"),
         ("17", "La Entrada Middle School"), ("18", "Garfield Elementary"), ("19", "Gabriela Mistral Elementary"),
         ("20", "The Carey School"), ("21", "Woodland School"), ("22", "Herbert Hoover Elementary"),
         ("23", "Vargas Elementary"), ("24", "Barron Park Elementary"), ("25", "Addison Elementary"),
         ("26", "Henry Ford Elementary"), ("27", "Lakeside"), ("28", "Duveneck Elementary")]

# Stripe payment links (paste the links here when created; empty = Register goes to the contact page)
WHITE_OAKS_SOCCER_PAY = "https://form.fillout.com/t/fZKjShrX1mus"
WHITE_OAKS_BASKETBALL_PAY = "https://form.fillout.com/t/fHQF7k7taRus"
NORTH_STAR_FLAG_PAY = "https://form.fillout.com/t/37iVkHAcLmus"
# Stripe checkout for each registration form (shown as "Pay online" under Register)
STRIPE_LINKS = {
    WHITE_OAKS_SOCCER_PAY: "https://buy.stripe.com/aFabJ284CcfmfSwfKSafS21",
    WHITE_OAKS_BASKETBALL_PAY: "https://buy.stripe.com/9B6cN6doWcfmcGk9muafS22",
    NORTH_STAR_FLAG_PAY: "https://buy.stripe.com/cNicN6bgOgvCeOsgOWafS23",
}

PROGRAMS = [  # (school, sport key, sport, day, dates, time, location, note, price, registration form URL or "")
    ("Vale Verde Elementary", "soccer", "Soccer · Winter", "Mondays", "Jan 11 – Mar 22, 2027", "2:45 – 3:45 PM", "School grass field", "Grades K to 5 · No class 1/18, 2/15", "", "https://form.fillout.com/t/vpZ1jY8saPus"),
    ("Gabriela Mistral", "soccer", "Soccer · Winter", "Tuesdays", "Nov 10 to Jan 19", "2:40 to 3:40 PM", "Grass field", "Grades K to 5 · 8 classes · No class 11/24, 12/22, 12/29 · Outdoors only, canceled if it rains", "$320", "https://form.fillout.com/t/4THBhac9h8us"),
    ("Gabriela Mistral", "basketball", "Basketball · Winter", "Wednesdays", "Nov 18 to Jan 27", "2:40 to 3:40 PM", "Outdoor basketball courts", "Grades K to 5 · 8 classes · No class 11/25, 12/23, 12/30 · Outdoors only, canceled if it rains", "$320", "https://form.fillout.com/t/1GMmae2JECus"),
    ("North Star Academy", "football", "Flag Football · Winter", "Mondays", "Dec 7 – Feb 22", "3:15 – 4:15 PM", "Field", "Co-ed · Grades 3 to 5 · 7 classes: 12/7, 12/14, 1/11, 1/25, 2/1, 2/8, 2/22", "$320", NORTH_STAR_FLAG_PAY),
    ("Brittan Acres", "cheer", "Cheerleading", "Fridays", "Nov 6 – Jan 29", "2:35 – 3:35 PM", "Multi-purpose room", "No class 11/27, 12/18, 12/24, 12/31", "", "https://form.fillout.com/t/v3YKqY7rZZus"),
    ("North Star Academy", "run", "Run Club / Track &amp; Field", "Tuesdays", "Dec 1 – Feb 23", "3:10 – 4:10 PM", "Field", "No class 12/22, 12/29, 2/16", "$399", "https://form.fillout.com/t/1BTtzcDc8Wus"),
    ("Addison Elementary", "soccer", "Soccer", "Wednesdays", "January 13 – March 31, 2027", "1:30 – 2:30 PM", "Grass field", "", "", "https://form.fillout.com/t/dC7838s4BYus"),
    ("Lakeside", "soccer", "Soccer · Winter", "Mondays", "Jan 4 – Mar 15, 2027", "2:40 – 3:40 PM", "Grass field", "No class 1/18, 2/15", "$480", "https://form.fillout.com/t/wRmNAZVfuSus"),
    ("White Oaks", "basketball", "Basketball · Winter", "Thursdays", "Nov 12 – Jan 21", "2:40 – 3:40 PM", "Basketball court", "8 classes · No class 11/26, 12/24, 12/31", "$360", WHITE_OAKS_BASKETBALL_PAY),
    ("White Oaks", "soccer", "Soccer · Winter", "Mondays", "Nov 30 – Feb 22", "2:40 – 3:40 PM", "Grass field", "8 classes · No class 12/21, 12/28, 1/4, 1/18, 2/15", "$360", WHITE_OAKS_SOCCER_PAY),
    ("San Miguel", "run", "Run Club", "Tuesdays", "Jan 12 – Mar 16", "2:20 – 3:20 PM", "San Miguel · Location to be announced", "8 classes: 1/12, 1/26, 2/2, 2/9, 2/23, 3/2, 3/9, 3/16<br>TDL · 12:35 – 1:35 PM on 1/12, 2/9, 3/9<br>No class 1/19, 2/16", "$180", "https://form.fillout.com/t/eQreDjECVMus"),
    ("Ponderosa", "soccer", "Soccer", "Thursdays", "Sep 17 – Nov 5", "2:40 – 3:40 PM", "Grass field", "Supervision begins at 2:00 PM", "$360", "reg-ponderosa-soccer"),
    ("Bowman", "basketball", "Basketball", "Tuesdays", "Sep 29 – Dec 1", "4:00 – 5:00 PM", "Basketball court", "", "$449", "reg-bowman-basketball"),
]

SAFETY = [
    ("Supervised at all times", "Every session is run by trained coaches and staff who stay with the group from check-in to pick-up."),
    ("Screened, trained coaches", "Our coaches go through rigorous screening, background checks and specialized coach training before they lead a group."),
    ("Clear rules &amp; routines", "Every session has the same expectations and structure, so kids know exactly what to expect and can focus on playing."),
    ("Built for their age", "Activities are developmentally appropriate and structured to reduce risk, with kids grouped so everyone is matched well."),
    ("Everyone belongs", "Coaches actively watch group dynamics and participation, and our programs are designed around positive behavior and inclusion."),
]

TESTIMONIALS = [
    ("We have been partnered with Stanford Park Sports since last school year and it has been a really great experience with them. All the sports programs they’ve brought onto our campus have been delivered with a lot of high energy and because of this we have increased the amount of classes they have to offer.",
     "Silicon Valley International School", "Partner school", "SV", "03"),
    ("We’ve been working with Stanford Park Sports at Acton Academy, and it has been a very positive partnership. They’ve supported us with reliable recess solutions, consistently bringing coaches over to run structured games and activities. They’ve also run strong soccer and basketball programs for our students, as well as multiple camps throughout 2025.",
     "Acton Academy SV", "Partner school", "AA", "09"),
]

SCHOOL_FORMATS = [
    ("backpack", "After School", "Enrichment right after the final bell, on your campus. Students go straight from class to coach.", "After the bell"),
    ("clipboard", "Physical Education", "Fully outsourced PE with experienced coaches and age-based progressions for every grade.", "During the school day"),
    ("sun", "Recess", "Structured, coach-led games during recess or lunch, so breaks are active and well supervised.", "Recess &amp; lunch"),
    ("sunrise", "Before School", "Morning sessions before the school day starts, held right on your campus.", "Before the bell"),
    ("tent", "Camps", "Full or half-day camps for your school during summer, winter and holiday breaks.", "Summer · Winter · Holiday"),
]

STEPS = [("Reach out", "Tell us about your school, your students and what you\u2019re looking for."),
         ("We tailor it", "We build a program around your schedule, space and goals: after school, PE, recess, before school or camps."),
         ("Families sign up", "Parents register online, or through your school if you prefer to manage enrollment."),
         ("Students play", "Our trained coaches arrive ready to go, and students get active, confident and excited to come back.")]

FAQ = [
    ("What ages and grades do you work with?", "Our programs serve elementary and middle school students. Groups are organized so kids are matched with others their age and ability."),
    ("Where do programs take place?", "Most programs run right on your school’s campus, on its field or basketball court, so there’s no extra drop-off. Camps run during school breaks."),
    ("Which sports do you offer?", "Basketball, soccer, volleyball, tennis, flag football, cheerleading and run club, plus multi-sport programs that rotate through games and PE-style activities."),
    ("How do you keep students safe?", "Programs are supervised at all times by trained coaches and staff. Every coach goes through screening, background checks and specialized training, and each session follows clear rules and routines."),
    ("Can the program be customized for our school?", "Yes. We build every program around your school’s schedule, space and needs: after school, PE, recess, before school or camps."),
    ("How do families register?", "Families register online through our Programs page. Some schools manage registration themselves, and we can work either way."),
    ("Do you offer financial aid?", "Yes. Through the Stanford Park Sports Foundation, our 501(c)(3) nonprofit, we offer scholarships and free programs so every child can take part regardless of financial circumstances."),
]

# ---------------------------------------------------------------- shared chrome
FIELD_SVG = '''<div class="hero__field" aria-hidden="true"><svg viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" fill="none" stroke="currentColor" stroke-width="2">
<rect x="40" y="60" width="1360" height="780" rx="6"/><line x1="720" y1="60" x2="720" y2="840"/><circle cx="720" cy="450" r="130"/><circle cx="720" cy="450" r="5"/>
<!-- Basketball half: three-point arc, lane, free-throw circle, backboard and hoop. -->
<path d="M40 125H115A335 335 0 0 1 115 775H40"/>
<rect x="40" y="340" width="245" height="220"/>
<circle cx="285" cy="450" r="80"/>
<path d="M92 412V488M92 450H112"/><circle cx="124" cy="450" r="12"/>
<path d="M112 402a55 55 0 0 1 0 96"/>
<rect x="1200" y="250" width="200" height="400"/><rect x="1330" y="350" width="70" height="200"/><path d="M1200 380a110 110 0 0 0 0 140"/></svg></div>'''


NOINDEX = '<meta name="robots" content="noindex, nofollow">\n'


def head(title, desc, page):
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{NOINDEX if page in ("options.html", "hero-options.html") else ""}<meta name="theme-color" content="#8e1316">
<meta name="format-detection" content="telephone=no">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="canonical" href="{SITE_URL}/{"" if page == "index.html" else page}">
<meta property="og:url" content="{SITE_URL}/{"" if page == "index.html" else page}">
<meta property="og:image" content="https://stanfordparksports.com/assets/img/og-card-italic-20261209.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://stanfordparksports.com/assets/img/og-card-italic-20261209.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css?v={"20261204offerings" if page in ("index.html", "about.html", "private-group-training.html", "sps-academy.html") else ("20261121payment" if page == "help-more-kids-play.html" else "20261109")}">
</head>
<body data-page="{page}">
<a class="skip-link" href="#main">Skip to content</a>
'''


def header(page):
    links = "".join(f'<a href="{h}"{CUR if h == page else ""}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<li><a class="m-link" href="{h}"{CUR if h == page else ""}>{t}</a></li>' for h, t in [("index.html", "Home")] + NAV)
    program_options = '<a href="/programs.html">On-Campus Programs</a><a href="/sps-academy.html">Off-Campus Programs</a>'
    links = links.replace('<a href="programs.html"' + (CUR if page == "programs.html" else "") + '>Programs</a>', '<details class="academy-nav"><summary>Programs <span aria-hidden="true">⌄</span></summary><div class="academy-dropdown">' + program_options + '</div></details>')
    mlinks = mlinks.replace('<li><a class="m-link" href="programs.html"' + (CUR if page == "programs.html" else "") + '>Programs</a></li>', '<li><details class="academy-mobile"><summary>Programs <span aria-hidden="true">⌄</span></summary><div class="academy-mobile__links">' + program_options + '</div></details></li>')
    links += '<a href="/sps-academy.html">SPS Academy</a>'
    mlinks += '<li><a class="m-link" href="/sps-academy.html">SPS Academy</a></li>'
    return f'''<header class="site-header">
  <div class="container nav">
    <a class="brand" href="index.html" aria-label="Stanford Park Youth Sports home"><img src="assets/img/logo.png" alt="Stanford Park Youth Sports" width="640" height="184"></a>
    <nav class="nav-links" aria-label="Main">{links}</nav>
    <div class="nav-cta">
      <a class="btn btn--sm nav-donate" href="{DONATE_URL}">{icon("heart")} Donate</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true">
  <nav aria-label="Mobile"><ul>{mlinks}</ul></nav>
  <div class="mobile-menu__foot">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
  </div>
</div>
'''


def footer():
    return f'''<footer class="site-footer on-dark">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo-chip" href="index.html" aria-label="Stanford Park Youth Sports home"><img src="assets/img/logo.png" alt="Stanford Park Youth Sports" width="640" height="184" loading="lazy"></a>
        <p>Building skills, confidence, and character since 2021. Growing youth sports across California.</p>
        <p class="footer-np">{icon("shield")} <span>Stanford Park Sports Foundation is a registered 501(c)(3) nonprofit. EIN {EIN}. Donations are tax-deductible.</span></p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul class="footer-links">
          <li><a href="about.html">About us</a></li>
          <li><a href="/about.html#grow-with-sps">Grow With SPS</a></li>
          <li><a href="programs.html">Current programs</a></li>
          <li><a href="/sps-academy.html">SPS Academy</a></li>
          <li><a href="schools.html">For schools</a></li>
          <li><a href="get-involved.html">Get involved</a></li>
          <li><a href="{DONATE_URL}">Donate</a></li>
        </ul>
      </div>
      <div>
        <h4>Programs</h4>
        <ul class="footer-links">
          <li><a href="about.html#offerings">After school</a></li>
          <li><a href="about.html#offerings">Physical education</a></li>
          <li><a href="about.html#offerings">Recess</a></li>
          <li><a href="about.html#offerings">Before school</a></li>
          <li><a href="about.html#offerings">Camps</a></li>
          <li><a href="/sps-academy.html">Off-Campus Programs</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul class="footer-contact">
          <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-word" aria-hidden="true">We build character</div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Stanford Park Sports Foundation · 501(c)(3) nonprofit · EIN {EIN}</span>
      <span class="footer-tagline">We do more than coach. We build character.</span>
    </div>
  </div>
</footer>
<script src="assets/js/site.js?v=20261126" defer></script>
</body>
</html>
'''


def mpic(mphoto, photo, alt):
    return (f'<picture><source media="(max-width: 960px)" srcset="assets/img/p{mphoto}-800.webp 800w, assets/img/p{mphoto}-1600.webp 1600w" sizes="100vw">'
            + img(photo, alt, eager=True) + '</picture>')


def page_hero(crumb, lines, lede, photo, alt, actions="", mphoto=None, note="", msmall=False, caption=""):
    title = "".join(f'<span class="line"><span{OUTC if o else ""}>{t}</span></span>' for t, o in lines)
    return f'''<section class="page-hero{' page-hero--msmall' if msmall else ''}">
  {FIELD_SVG}
  <div class="container page-hero__grid"{' style="align-items:start"' if caption else ""}>
    <div class="page-hero__copy">
      <nav class="crumbs fade-up" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
      <h1 class="display page-hero__title text-maroon">{title}</h1>
      <p class="lede fade-up d2">{lede}</p>
      {f'<p class="page-hero__note m-only">{note}</p>' if note else ""}
      {f'<div class="btn-row fade-up d3">{actions}</div>' if actions else ""}
    </div>
    {'<div style="max-width:540px;width:100%;justify-self:center">' if caption else ""}<div class="page-hero__media"{' style="aspect-ratio:1828/1294;border-radius:32px;animation:none"' if caption else ""}>{mpic(mphoto, photo, alt) if mphoto else img(photo, alt, eager=True, extra=' style="height:100%;display:block;object-fit:cover;object-position:50% 100%"' if caption else "")}</div>{f'<p style="margin:14px 0 0;font-weight:700;color:#971719">{caption}</p></div>' if caption else ""}
  </div>
</section>
'''


def sports_band(reverse=False):
    items = ""
    for i, (k, name, _) in enumerate(SPORTS):
        items += f'<span class="{"o" if i % 2 else ""}">{name}</span>{icon(k, sw=1.6)}'
    track = f'<div class="marquee__track">{items}</div>'
    return f'''<div class="band-clip"><div class="band{" band--flat" if reverse else ""}" aria-label="Sports we offer: {", ".join(s[1] for s in SPORTS)}">
  <div class="marquee{" marquee--reverse" if reverse else ""}" aria-hidden="true">{track}{track}</div>
</div></div>'''


def foundation_section():
    return f'''<section class="section" aria-labelledby="fdn-title">
  <div class="container">
    <div class="fdn reveal-scale">
      <div class="fdn__brand">
        <div class="fdn__logo"><img src="assets/img/foundation-logo.png" alt="Stanford Park Sports Foundation" width="1515" height="513" loading="lazy"></div>
        <dl class="fdn__facts">
          <div><dt>Status</dt><dd>Registered 501(c)(3) nonprofit</dd></div>
          <div><dt>EIN</dt><dd>{EIN}</dd></div>
          <div><dt>Donations</dt><dd>Tax-deductible</dd></div>
        </dl>
      </div>
      <div class="fdn__copy">
        <span class="eyebrow">We’re a nonprofit</span>
        <h2 id="fdn-title" class="display h-lg"><span style="display:block;white-space:nowrap">Every kid</span><span class="outline" style="display:block;font-size:.84em;white-space:nowrap">gets to play.</span></h2>
        <p class="lede">Stanford Park Sports is run by the Stanford Park Sports Foundation, a registered 501(c)(3) nonprofit. Too many children in underserved California schools are left out of sports because of cost or access. We change that with scholarships, free programs and new school partnerships.</p>
        <ul class="checks">
          <li>{icon("check", sw=3)} Scholarships and free programs for families who need them</li>
          <li>{icon("check", sw=3)} Programs for schools affected by funding cuts</li>
          <li>{icon("check", sw=3)} Gifts fund coaching, equipment and programs in underserved communities</li>
        </ul>
        <div class="btn-row">
          <a class="btn" href="{DONATE_URL}">Donate now {icon("heart")}</a>
          <a class="btn btn--ghost" href="donate.html">About the Foundation</a>
        </div>
      </div>
    </div>
  </div>
</section>'''


def donate_band():
    return f'''<section class="section" aria-labelledby="donate-title">
  <div class="container">
    <div class="donate-band on-dark reveal-scale">
      {icon("basketball", "donate-band__art", 0.6)}
      <div class="donate-band__copy">
        <span class="eyebrow">Stanford Park Sports Foundation</span>
        <h2 id="donate-title" class="display h-lg">Every kid<br><span class="outline">gets to play.</span></h2>
        <p class="lede">Help us bring our programs to more schools serving under-resourced kids and families. Your gift goes directly to scholarships and free programs.</p>
      </div>
      <div class="donate-band__side">
        <span class="pill-note">{icon("shield")} <span>501(c)(3) nonprofit · Tax-deductible<span class="np-ein"><span class="np-sep"> · </span>EIN {EIN}</span></span></span>
        <div class="btn-row">
          <a class="btn btn--cream" href="{DONATE_URL}">Donate now {icon("heart")}</a>
          <a class="btn btn--outline-cream" href="donate.html">Ways to give</a>
        </div>
      </div>
    </div>
  </div>
</section>'''


def quotes_section():
    cards = ""
    for i, (q, who, role, ini, logo) in enumerate(TESTIMONIALS):
        cards += f'''<figure class="quote reveal">
        <div class="quote__mark" aria-hidden="true">&ldquo;</div>
        <blockquote><p>{q}</p></blockquote>
        <figcaption>{logo_tile(logo, who, "quote__logo")}<span><strong>{who}</strong><span>{role}</span></span></figcaption>
      </figure>'''
    return f'''<section class="section" aria-labelledby="quotes-title">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">In their words</span>
      <h2 id="quotes-title" class="display h-lg">What schools <span class="outline">say</span></h2>
    </div>
    <div class="quotes" data-stagger="0.12">{cards}</div>
  </div>
</section>'''


def logo_tile(n, name, cls="logo-tile"):
    return f'<span class="{cls}" title="{name}"><img src="assets/img/logos/school-{n}.webp" alt="{name} logo" loading="lazy" decoding="async"></span>'


FORMAT_PHOTOS = {"backpack": ("flagcard", "Flag football team in Stanford Park Sports Foundation shirts smiling on their school field after school"),
                 "clipboard": ("tenniscard", "Stanford Park Sports coach taking a selfie with uniformed students holding up tennis rackets during PE"),
                 "sun": ("cheer", "Girls cheerleading with arms raised in Stanford Park Sports Foundation shirts at summer camp"),
                 "sunrise": ("n22", "Stanford Park Sports coach and students with basketballs on the school blacktop"),
                 "tent": ("i6941", "Large camp group in red and white jerseys with four Stanford Park Sports coaches in a gym")}
STEP_ICONS = ["phone", "clipboard", "users", "soccer"]


def format_cards(items):
    out = ""
    for i, (ic, t, d, w) in enumerate(items):
        n, alt = FORMAT_PHOTOS[ic]
        out += f'''<article class="format format--photo reveal">
        {img(n, alt, sizes="(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 33vw", cls="format__bg")}
        <div class="format__top"><span class="format__no">0{i+1}</span><span class="format__when">{w}</span></div>
        <div class="format__body">
          <div class="format__icon">{icon(ic, sw=1.8)}</div>
          <h3>{t}</h3><p>{d}</p>
        </div>
      </article>'''
    return out


def offering_cards():
    entries = [
        ("On-Campus Enrichment Programs", "After-school · PE · Recess · Before-school · Camps", "Professional coaching on your school campus in basketball, soccer, volleyball, tennis, flag football, cheerleading, and run club—with programs that fit your school community.", "oncampus-group-20261206", "Stanford Park Sports coaches and students together on the school basketball court", "/programs.html"),
        ("Off-Campus Skill Training", "SPS Academy", "Build fundamentals, confidence, and a love for the game with friendly coaching beyond the school day.", "i5196", "Young basketball players with their coach", "/sps-academy.html"),
        ("Private Training", "Group &amp; individual", "Personalized coaching for your child or a group of friends. We coordinate the coach, enrollment, payments, and location.", "private3475", "Three young athletes smiling in Stanford Park Sports Foundation shirts", "/private-group-training"),
        ("Camps", "Summer · Holidays · School breaks", "Stay active, make friends, and enjoy more time playing sports during school breaks. Ask us about upcoming camps.", "camps7368", "SPS Academy athletes and coaches together in front of the Stanford Park Sports bus", "/contact.html?interest=Camps"),
    ]
    def offering_media(photo, alt, title):
        if title == "Off-Campus Skill Training":
            photos = [("i5196", "Basketball players with their SPS coach"), ("i1035", "SPS soccer players with their coach on the field"), ("sc7400", "Coach guiding young athletes through core strength training"), ("flagcard", "Young flag football players on the field")]
            tiles = "".join('<div style="min-width:0;min-height:0;overflow:hidden">' + img(key, caption, sizes="(max-width:700px) 50vw, 25vw") + '</div>' for key, caption in photos)
            return '<div class="offering-card__photo" style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:4px;background:#fffdf8">' + tiles + '</div>'
        return '<div class="offering-card__photo">' + img(photo, alt, sizes="(max-width:700px) 100vw, 50vw", extra=' style="object-position:50% 100%"' if photo == 'oncampus-group-20261206' else ' style="object-position:50% 65%;transform:scale(1.25);transform-origin:50% 65%"' if photo == 'camps7368' else '') + '</div>'
    return "".join(f'''<article class="offering-card reveal">{offering_media(photo, alt, title)}<div class="offering-card__copy"><h3>{title}</h3><p class="offering-card__label">{label}</p><p>{description}</p><a class="btn" href="{url}">Explore<span class="sr-only"> {title}</span></a></div></article>''' for title, label, description, photo, alt, url in entries)


def step_cards():
    return "".join(f'''<div class="step reveal"><div class="step__card"><span class="step__icon">{icon(STEP_ICONS[i], sw=1.8)}</span><h3>{t}</h3><p>{d}</p></div></div>''' for i, (t, d) in enumerate(STEPS))


def schools_marquee(top=False):
    half = (len(LOGOS) + 1) // 2
    def row(items, rev):
        tiles = "".join(logo_tile(n, name) for n, name in items)
        return f'<div class="marquee{" marquee--reverse" if rev else ""}" aria-hidden="true"><div class="marquee__track">{tiles}</div><div class="marquee__track">{tiles}</div></div>'
    return f'''<section class="section" aria-labelledby="schools-title" style="padding-top:{'clamp(56px,7vw,96px)' if top else '0'}">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">{"Our partner schools" if top else "Our partners"}</span>
        <h2 id="schools-title" class="display h-lg">Trusted by <span class="text-maroon">50+</span><br><span class="outline">California schools</span></h2>
      </div>
      <p class="lede">Trusted by public and private schools across the Bay Area, Orange County, Sacramento, and beyond.</p>
    </div>
  </div>
  <p class="sr-only">Partner schools include: {", ".join(SCHOOLS)}.</p>
  <div class="schools-marquee logos-marquee reveal">{row(LOGOS[:half], False)}{row(LOGOS[half:], True)}</div>
</section>'''


def write(name, html):
    if name.startswith("academy/"):
        html = re.sub(r'((?:href|src|srcset)=")((?:assets/|(?:index|about|programs|schools|donate|get-involved|contact)\.html)[^"]*)', r'\1/\2', html)
        # Every URL in a responsive image srcset must resolve from the site root.
        html = html.replace(', assets/', ', /assets/')
    os.makedirs(os.path.dirname(os.path.join(SITE, name)), exist_ok=True)
    with open(os.path.join(SITE, name), "w") as f:
        f.write(html)
    print("wrote", name)


# ================================================================= HOME
def home():
    formats = offering_cards()
    sports = "".join(f'''<article class="sport reveal">{icon(k, "sport__icon", 1.6)}<div><h3>{n}</h3><p>{d}</p></div></article>''' for k, n, d in SPORTS)
    sports += f'''<a class="sport sport--more reveal" href="contact.html">{icon("plus", "sport__icon", 1.6)}<div><h3>And more</h3><p>Have something specific in mind? Ask us.</p></div></a>'''
    trust = "".join(f'<li class="trust__item reveal"><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in SAFETY)
    steps = step_cards()

    gal = [("5063", "Smiling students holding soccer balls with their coach on a school field"),
           ("cheergroup", "Summer camp cheerleading team in Stanford Park Sports Foundation shirts"),
           ("i2301", "Coach with a group of smiling students after school by the fence"),
           ("5190", "Group of young players at the goal with their coach"),
           ("i1035", "Students in Foundation shirts having fun at soccer with their coach"),
           ("i3476", "Three smiling girls in Stanford Park Sports Foundation shirts"),
           ("5224", "Coach smiling with a soccer ball on the school field"),
           ("i1034", "Students with basketballs and their coach on the school blacktop"),
           ("flag", "Flag football team in Foundation shirts holding footballs"),
           ("i4053", "Students gathered around their coach on a bright teal outdoor court"),
           ("i1028", "Group of students with basketballs on an outdoor school court")]
    items = ""
    for i, g in enumerate(gal):
        if isinstance(g, str):
            items += f'<div class="gallery__item gallery__item--word{" o" if i % 2 else ""}" aria-hidden="true">{g}</div>'
        else:
            gimg = img(g[0], g[1], sizes="(max-width: 960px) 80vw, 560px")
            items += f'<figure class="gallery__item" style="margin:0">{gimg}</figure>'

    body = f'''<main id="main">
<section class="hero" aria-labelledby="hero-title">
  {FIELD_SVG}
  <div class="container hero__grid">
    <div class="hero__copy">
      <div class="hero__mbg">{img("5220", "Stanford Park Sports coach blowing a whistle while coaching", sizes="100vw", eager=True)}<span class="hero__mchip">{icon("shield")}501(c)(3) nonprofit · California · Since 2021</span></div>
      <span class="np-badge fade-up">{icon("shield")} Registered 501(c)(3) nonprofit</span>
      <span class="eyebrow fade-up">Sports enrichment programs · California · Since 2021</span>
      <h1 id="hero-title" class="display hero__title hero__title--premier">
        <span class="line"><span>California’s premier</span></span>
        <span class="line"><span><em>Youth sports programs.</em></span></span>
      </h1>
      <p class="hero__subtitle fade-up d1">After-School · PE · Clinics · Camps · Private Training</p>
      <p class="lede fade-up d1">Professional coaching, school sports programs, and private training that build skills, confidence, and character. Find your program and explore our upcoming California locations.</p>
      <div class="btn-row hero-program-links fade-up d2">
        <a class="btn" href="contact.html">Partner with us {ARROW}</a>
        <a class="btn btn--ghost" href="programs.html">On-Campus Programs {ARROW}</a>
        <a class="btn btn--ghost" href="OFF_CAMPUS_HOME_LINK">Off-Campus Programs {ARROW}</a>
      </div>
    </div>

    <div class="collage" aria-label="Photos from our programs">
      <div class="collage__layer collage__main" data-depth="0.4">{img("n23", "Stanford Park Sports coach in a shirt reading We do more than coach. We build character, leading a group of students with basketballs on a school court", sizes="(max-width: 960px) 90vw, 45vw", eager=True, extra=' style="object-position:28% 50%"')}</div>
      <div class="collage__layer collage__b" data-depth="1.1"><figure class="polaroid" style="margin:0;position:relative">{img("n544", "Stanford Park Sports coaching team smiling together on a school blacktop", sizes="260px", eager=True)}<figcaption>Coach-led</figcaption></figure></div>
      <div class="collage__layer collage__a" data-depth="1.4"><figure class="polaroid" style="margin:0;position:relative"><div style="overflow:hidden;border-radius:6px">{img("flagcard", "Young flag football players in Stanford Park Sports shirts on the field", sizes="260px", eager=True, extra=' style="transform:scale(1.2);transform-origin:50% 45%"')}</div><figcaption>On/Off your campus</figcaption></figure></div>
      <div class="collage__layer badge-spin" data-depth="0.9" aria-hidden="true">
        <svg class="ring" viewBox="0 0 200 200"><defs><path id="circ" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text><textPath href="#circ" textLength="486" lengthAdjust="spacing">TRUSTED BY CALIFORNIA SCHOOLS · 1,000+ KIDS EVERY WEEK ·</textPath></text></svg>
        <span class="badge-spin__center"><b>50+</b><small>Schools</small></span>
      </div>
      <div class="collage__layer sticker" data-depth="1.6" aria-hidden="true">Since 2021</div>
    </div>
  </div>
  <div class="container hero-stats" aria-label="By the numbers">
    <div class="stats" data-stagger="0.08">
      <div class="stat reveal">{icon("school", "corner", 1.5)}<span class="stat__num" data-count="50" data-suffix="+">50+</span><span class="stat__label">Partner schools, public and private</span></div>
      <div class="stat reveal">{icon("users", "corner", 1.5)}<span class="stat__num" data-count="1000" data-suffix="+">1,000+</span><span class="stat__label">Students playing every week</span></div>
    </div>
  </div>
</section>


{sports_band()}

{schools_marquee(top=True)}

<section class="section" id="california-locations" aria-labelledby="california-title" style="background:#f5ebdf;position:relative;isolation:isolate;overflow:hidden"><svg class="california-sports-backdrop" aria-hidden="true" focusable="false" viewBox="0 0 1440 1500" preserveAspectRatio="xMidYMin slice" style="position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none"><defs><radialGradient id="california-sports-glow"><stop stop-color="#971719" stop-opacity=".075"/><stop offset="1" stop-color="#971719" stop-opacity="0"/></radialGradient><pattern id="sps-map-grid" width="72" height="72" patternUnits="userSpaceOnUse"><path d="M72 0H0V72" fill="none" stroke="#971719" stroke-opacity=".035" stroke-width="1"/></pattern><g id="sps-location-pin"><path d="M0 38C-10 22-27 7-27-12a27 27 0 0 1 54 0C27 7 10 22 0 38Z"/><circle cy="-12" r="10"/></g></defs><rect width="1440" height="1500" fill="url(#sps-map-grid)"/><circle cx="1220" cy="180" r="500" fill="url(#california-sports-glow)"/><g fill="none" stroke="#971719" stroke-width="2.5" opacity=".13"><g transform="translate(1010 45) rotate(18)"><rect width="360" height="230" rx="7"/><path d="M180 0v230M0 70h60v90H0M360 70h-60v90h60"/><circle cx="180" cy="115" r="43"/><path d="M60 75a55 55 0 0 1 0 80M300 75a55 55 0 0 0 0 80"/></g><g transform="translate(810 65) rotate(-14)"><circle r="58"/><path d="M-58 0H58M0-58V58M-41-41C20-20 20 20 41 41M41-41C-20-20-20 20-41 41"/></g><g transform="translate(1360 700) rotate(20)"><rect x="-105" y="-220" width="210" height="440" rx="100"/><rect x="-87" y="-202" width="174" height="404" rx="82"/><rect x="-69" y="-184" width="138" height="368" rx="64"/><path d="M-105 0h210"/></g><g transform="translate(-75 1010) rotate(-22)"><rect x="-180" y="-240" width="360" height="480"/><path d="M-180 0h360M-60-240v120H60v-120M-60 240V120H60v120"/><circle r="65"/></g><g transform="translate(1320 1210)"><circle r="76"/><path d="m0-30 29 21-11 34h-36L-29-9ZM0-30v-46M29-9l43-15M18 25l28 36M-18 25l-28 36M-29-9l-43-15"/></g></g><g fill="none" stroke="#971719" stroke-width="2" opacity=".18"><path d="M650 180C720 290 1160 170 1260 330S1060 580 1190 710 1330 870 1235 1055" stroke-dasharray="5 11" stroke-linecap="round"/><use href="#sps-location-pin" transform="translate(650 145) scale(.8)"/><use href="#sps-location-pin" transform="translate(1250 330) scale(.9)"/><use href="#sps-location-pin" transform="translate(1190 710) scale(.8)"/><use href="#sps-location-pin" transform="translate(1235 1055) scale(.9)"/><circle cx="650" cy="180" r="32" opacity=".5"/><circle cx="1250" cy="365" r="39" opacity=".5"/></g><g fill="none" stroke="#971719" stroke-width="2.5" opacity=".14"><g transform="translate(1030 490) rotate(-18)"><circle r="62"/><path d="M0 0C-15-24-9-48 6-62M0 0C28 0 46 17 52 34M0 0C-13 23-36 29-57 24M-31-53C-44-26-43 0-26 20M61-8C36-24 12-29-9-15M-25 57C4 57 27 46 34 23"/></g><g transform="translate(790 390) rotate(28)"><ellipse rx="36" ry="54"/><ellipse rx="29" ry="46"/><path d="M-22-30h44M-27-15h54M-29 0h58M-27 15h54M-22 30h44M-14-40v80M0-46v92M14-40v80M-18 47-9 83H9l9-36M-9 83v58H9V83"/><circle cx="86" cy="40" r="24"/><path d="M70 22C94 27 100 44 100 58M66 54C84 54 94 41 96 21"/></g><g transform="translate(960 1140) rotate(-12)"><rect x="-130" y="-80" width="260" height="160"/><rect x="-100" y="-80" width="200" height="160"/><path d="M0-80V80M-100 0h200M-100-40h200M-100 40h200" stroke-dasharray="3 6"/></g><g transform="translate(310 1350) rotate(16)"><path d="M-70-25Q0-62 70-25Q0 42-70-25Z"/><path d="M-40-32Q0-42 40-32M-24-39v20M-8-41v20M8-41v20M24-39v20"/></g></g></svg><div class="container"><h2 id="california-title" class="display h-lg" style="margin:20px 0">Find SPS<br><span style="color:#971719">near you.</span></h2><p class="lede">Explore our current programs and the communities we’re planning to serve next.</p><div role="group" aria-label="Program type" class="location-program-toggle"><button type="button" data-location-type="on" aria-pressed="true">On-Campus Programs</button><button type="button" data-location-type="off" aria-pressed="false">Off-Campus Programs</button></div><div class="california-locations-layout" style="display:grid;grid-template-columns:minmax(240px,.8fr) minmax(0,1.4fr);gap:48px;align-items:center;margin-top:36px">
<div id="campus-location-map" style="max-width:420px;width:100%;margin:auto"><svg viewBox="0 0 420 540" role="img" aria-labelledby="cal-map-title cal-map-desc"><title id="cal-map-title">Current and planned SPS regions in California</title><desc id="cal-map-desc">Northern California, Sacramento, and Orange County programs are available. Santa Cruz, Santa Barbara, and San Diego are coming soon. Markers show approximate regions.</desc><path d="M80 20H226L218 176 330 340 355 367 350 408 380 456 365 495 283 504 260 467 210 453 180 410 158 387 150 350 125 320 110 282 99 250 86 226 80 190 59 170 60 135 48 110 55 76Z" fill="#fffdf8" stroke="#971719" stroke-width="3" stroke-linejoin="round"/><g fill="#971719" font-family="Arial,sans-serif" font-size="13" font-weight="700"><polygon points="95.0,199.0 97.5,205.5 104.5,205.9 99.1,210.3 100.9,217.1 95.0,213.3 89.1,217.1 90.9,210.3 85.5,205.9 92.5,205.5" fill="#971719"/><text x="110" y="213">Northern California</text><polygon points="153.0,149.0 155.5,155.5 162.5,155.9 157.1,160.3 158.9,167.1 153.0,163.3 147.1,167.1 148.9,160.3 143.5,155.9 150.5,155.5" fill="#971719"/><text x="169" y="163">Sacramento</text><circle cx="112" cy="253" r="7" fill="#fffdf8" stroke="#971719" stroke-width="3"/><text x="128" y="257">Santa Cruz</text><circle cx="200" cy="391" r="7" fill="#fffdf8" stroke="#971719" stroke-width="3"/><text x="24" y="395">Santa Barbara</text><path d="M126 391h62" stroke="#971719"/><polygon points="285.0,422.0 287.5,428.5 294.5,428.9 289.1,433.3 290.9,440.1 285.0,436.3 279.1,440.1 280.9,433.3 275.5,428.9 282.5,428.5" fill="#971719"/><text x="212" y="454">Orange County</text><circle cx="327" cy="479" r="7" fill="#fffdf8" stroke="#971719" stroke-width="3"/><text x="242" y="523">San Diego</text></g></svg><p style="font-size:.85rem;color:#665858;text-align:center"><span style="color:#971719">★</span> Programs available &nbsp; ○ Coming soon<br>Approximate region locations</p></div>
<div id="campus-location-cards" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:16px"><a href="/programs.html?location=Northern%20California" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Northern California</h3><p style="margin-top:10px;color:#971719;font-weight:700">Programs Available</p><p style="margin-top:12px">View school programs →</p></a><a href="/programs.html?location=Sacramento" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Sacramento</h3><p style="margin-top:10px;color:#971719;font-weight:700">Programs Available</p><p style="margin-top:12px">View school programs →</p></a><a href="/programs.html?location=Orange%20County" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Orange County</h3><p style="margin-top:10px;color:#971719;font-weight:700">Programs Available</p><p style="margin-top:12px">View school programs →</p></a><a href="/programs.html?location=San%20Diego" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">San Diego</h3><p style="margin-top:10px;color:#971719;font-weight:700">Coming Soon</p><p style="margin-top:12px">Explore this location →</p></a><a href="/programs.html?location=Santa%20Cruz" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Santa Cruz</h3><p style="margin-top:10px;color:#971719;font-weight:700">Coming Soon</p><p style="margin-top:12px">Explore this location →</p></a><a href="/programs.html?location=Santa%20Barbara" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Santa Barbara</h3><p style="margin-top:10px;color:#971719;font-weight:700">Coming Soon</p><p style="margin-top:12px">Explore this location →</p></a></div><div id="academy-location-map" hidden style="max-width:420px;width:100%;margin:auto"><svg viewBox="0 0 420 400" role="img" aria-label="Off-campus regions: Peninsula programs available; San Francisco and San Jose coming soon"><path d="M130 20 180 60 163 105 190 155 174 205 226 270 280 340 262 380 211 350 164 285 122 220 99 151 108 90Z" fill="#fffdf8" stroke="#971719" stroke-width="3"/><g fill="#971719" font-family="Arial,sans-serif" font-size="16" font-weight="700"><circle cx="143" cy="104" r="8" fill="#fffdf8" stroke="#971719" stroke-width="3"/><path d="M156 104h40" stroke="#971719"/><text x="205" y="110">San Francisco</text><polygon points="158.0,180.0 160.5,186.5 167.5,186.9 162.1,191.3 163.9,198.1 158.0,194.3 152.1,198.1 153.9,191.3 148.5,186.9 155.5,186.5" fill="#971719"/><path d="M172 190h28" stroke="#971719"/><text x="209" y="196">Peninsula</text><circle cx="230" cy="300" r="8" fill="#fffdf8" stroke="#971719" stroke-width="3"/><path d="M243 300h22" stroke="#971719"/><text x="274" y="306">San Jose</text></g></svg><p style="font-size:.85rem;color:#665858;text-align:center"><span style="color:#971719">★</span> Programs available &nbsp; ○ Coming soon<br>Approximate region locations</p></div><div id="academy-location-cards" hidden style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:16px"><a href="/sps-academy.html?area=peninsula#academy-programs" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">Peninsula</h3><p style="margin-top:10px;color:#971719;font-weight:700">Programs Available</p><p style="margin-top:12px">Explore off-campus programs →</p></a><a href="/sps-academy.html?area=sf#academy-programs" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">San Francisco</h3><p style="margin-top:10px;color:#971719;font-weight:700">Coming Soon</p><p style="margin-top:12px">Explore off-campus programs →</p></a><a href="/sps-academy.html?area=sj#academy-programs" style="display:block;border:1px solid #dcc9b2;background:#fffdf8;border-radius:18px;padding:24px;color:#211616;text-decoration:none"><h3 style="font-size:1.3rem;font-weight:800">San Jose</h3><p style="margin-top:10px;color:#971719;font-weight:700">Coming Soon</p><p style="margin-top:12px">Explore off-campus programs →</p></a></div></div>
<div style="margin-top:48px;padding:clamp(24px,4vw,44px);background:#971719;color:#fffdf8;border-radius:24px"><span class="eyebrow" style="color:inherit">Grow With SPS</span><h3 style="font-size:clamp(1.6rem,3vw,2.5rem);font-weight:800;margin:16px 0">Bring SPS to your community.</h3><p>Share our vision for youth sports across California. Connect with us about school partnerships, regional growth, and expansion opportunities.</p><a class="btn btn--cream" href="/about.html#grow-with-sps" style="margin-top:24px">Explore partnership opportunities {ARROW}</a></div></div></section><style>@media(max-width:760px){{.california-locations-layout{{grid-template-columns:1fr!important;gap:24px!important}}}}</style><style>.location-program-toggle{{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}}.location-program-toggle button{{font:inherit;font-weight:800;border:2px solid #971719;border-radius:12px;padding:14px 24px;color:#971719;background:#fffdf8;cursor:pointer}}.location-program-toggle button[aria-pressed="true"]{{background:#971719;color:#fffdf8}}.california-locations-layout>[hidden]{{display:none!important}}</style><script>(()=>{{const buttons=document.querySelectorAll('[data-location-type]');buttons.forEach(button=>button.addEventListener('click',()=>{{const off=button.dataset.locationType==='off';buttons.forEach(item=>item.setAttribute('aria-pressed',String(item===button)));['campus-location-map','campus-location-cards'].forEach(id=>document.getElementById(id).hidden=off);['academy-location-map','academy-location-cards'].forEach(id=>document.getElementById(id).hidden=!off);}}));}})();</script>


<section class="section" aria-labelledby="intro-title">
  <div class="container intro">
    <div class="intro__media reveal">
      <div class="frame"><picture><source media="(max-width: 960px)" srcset="assets/img/pn544-800.webp 800w, assets/img/pn544-1600.webp 1600w" sizes="100vw">{img("5220", "Stanford Park Sports coach with a whistle directing a session", extra=' data-parallax="0.12" style="object-position:42% 50%"')}</picture></div>
      <div class="tag"><strong>Reliable staffing</strong><span>The same trained coaches on your campus, every week.</span></div>
    </div>
    <div class="intro__copy">
      <span class="eyebrow reveal">Why schools choose us</span>
      <h2 id="intro-title" class="display h-lg reveal">A sports partner <span class="outline">you can count on</span></h2>
      <p class="lede reveal">We specialize in school programs. Our expert, caring coaches bring high-energy, skill-focused sessions to your campus every week, and we take care of the program so your team doesn’t have to.</p>
      <ul class="checks reveal">
        <li>{icon("check", sw=3)} Reliable staffing: the same trained coaches, every week</li>
        <li>{icon("check", sw=3)} Programs built around your bell schedule, space and goals</li>
        <li>{icon("check", sw=3)} Long-term partnerships: many schools add more programs over time</li>
        <li>{icon("check", sw=3)} Scholarships through our 501(c)(3), so no student is left out</li>
      </ul>
      <div class="btn-row reveal"><a class="btn" href="contact.html">Start a program {ARROW}</a><a class="link-arrow" href="about.html" style="align-self:center">Our story {ARROW}</a></div>
    </div>
  </div>
</section>




<section class="section" style="padding-top:0" aria-labelledby="formats-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Explore our programs</span>
        <h2 id="formats-title" class="display h-lg">Find your<br><span class="outline" style="display:block;white-space:nowrap;font-size:min(1em,14vw)">way to play.</span></h2>
      </div>
      <p class="lede">On campus, off campus, in a private session, or at camp—find the right fit for your child.</p>
    </div>
    <div class="program-offerings" data-stagger="0.1">{formats}</div>
  </div>
</section>

<section class="section steps-band on-dark" aria-labelledby="how-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">How it works</span>
        <h2 id="how-title" class="display h-lg">Up and running <span class="outline">in four steps</span></h2>
      </div>
      <p class="lede">From the first call to the first whistle, we make starting a program simple for your team.</p>
    </div>
    <div class="steps reveal-line" data-stagger="0.14">{steps}</div>
    <div class="steps-cta reveal"><a class="btn btn--cream" href="contact.html">Contact us {ARROW}</a><span>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></div>
  </div>
</section>

<section class="section" aria-labelledby="trust-title">
  <div class="container trust">
    <figure class="trust__media reveal" style="margin:0">
      <div class="frame">{img("coachteam", "Four Stanford Park Sports coaches in matching shirts and whistles in a school gym")}</div>
      <figcaption>Trained, background-checked coaches</figcaption>
    </figure>
    <div>
      <div class="section-head reveal" style="margin-bottom:32px">
        <span class="eyebrow">Safety &amp; supervision</span>
        <h2 id="trust-title" class="display h-lg">Active supervision, <span class="outline">not passive care</span></h2>
      </div>
      <ol class="trust__list">{trust}</ol>
    </div>
  </div>
</section>

<section class="section sports-wrap" aria-labelledby="sports-title">
  <div class="container sports-split">
    <div class="sports-split__head reveal">
      <span class="eyebrow">Our sports</span>
      <h2 id="sports-title" class="display h-lg sports-split__title"><span>One partner.</span><span class="outline">Every sport.</span></h2>
      <p class="lede">Seven sports and counting, all taught by the same trained coaches, so your school only needs one partner.</p>
      <a class="btn" href="contact.html">Ask about a sport {ARROW}</a>
    </div>
    <div class="sports sports--compact" data-stagger="0.05">{sports}</div>
  </div>
</section>

<style>@media(max-width:960px){{.home-academy[aria-labelledby="next-level-title"] .container{{grid-template-columns:minmax(0,1fr) 90px!important;gap:20px 16px!important}}.home-academy[aria-labelledby="next-level-title"] .container>div:first-child{{display:contents}}.home-academy[aria-labelledby="next-level-title"] .section-head{{grid-column:1/-1;margin-bottom:0}}.home-academy[aria-labelledby="next-level-title"] .btn{{grid-column:1;justify-self:start;padding:16px;font-size:.85rem}}.home-academy__brand{{max-width:90px!important;grid-column:2}}}}</style>
<section class="section home-academy" aria-labelledby="next-level-title">
  <div class="container" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));align-items:center;gap:48px"><div>
    <div class="section-head"><span class="eyebrow">Beyond school enrichment</span><h2 id="next-level-title" class="display h-lg">SPS Academy<br><span class="outline">Take your game to another level</span></h2><p class="lede">Join our off-campus training with experienced coaches who help you build skills, strength, and confidence.</p></div>
    <a class="btn" href="ACADEMY_EXPLORE_LINK">Explore SPS Academy {ARROW}</a>
    </div><div class="home-academy__brand" style="width:100%;max-width:440px;justify-self:center;mix-blend-mode:multiply">{img("sps-academy-shield", "SPS Academy shield logo with sports and strength training icons", extra=' style="width:100%;height:auto;object-fit:contain"')}</div>
  </div>
</section>

<section class="gallery gallery--light gallery--photos" aria-label="Photos from our school programs">
  <div class="marquee photo-marquee"><div class="marquee__track">{items}</div><div class="marquee__track" aria-hidden="true">{items}</div></div>
</section>

{foundation_section()}

<section class="section" style="padding-top:0" aria-label="Get started">
  <div class="container cta-split" data-stagger="0.12">
    <a class="cta-card reveal" href="contact.html">
      {img("i5196", "", sizes="(max-width: 960px) 100vw, 50vw")}
      <span class="who">For schools</span>
      <h3>Bring SPS to your school</h3>
      <p>Tell us about your school and we’ll put together a program that fits your schedule and students.</p>
      <span class="btn btn--cream" style="align-self:flex-start">Partner with us {ARROW}</span>
    </a>
    <a class="cta-card reveal" href="programs.html">
      {img("5055", "", sizes="(max-width: 960px) 100vw, 50vw")}
      <span class="who">For parents</span>
      <h3>Find your school’s program</h3>
      <p>Already at a partner school? See current programs, schedules and pricing, and register online.</p>
      <span class="btn btn--cream" style="align-self:flex-start">View programs {ARROW}</span>
    </a>
  </div>
</section>
</main>
'''
    for destination in ("/academy/basketball", "/academy/athletic-performance"):
        body = body.replace(f'href="{destination}"', 'aria-disabled="true" style="opacity:.5;cursor:default"')
    body = body.replace("ACADEMY_EXPLORE_LINK", "/sps-academy.html")
    body = body.replace("OFF_CAMPUS_HOME_LINK", "/sps-academy.html")
    write("index.html", head("Stanford Park Youth Sports | Sports Programs for California",
                             "California’s premier sports enrichment program. Basketball, soccer, volleyball, tennis, flag football, cheerleading, and run club. Growing youth sports across California.",
                             "index.html") + header("index.html") + body + footer())


# ================================================================= ABOUT
def about():
    offers = offering_cards()
    body = f'''<main id="main">
{page_hero("About us", [("Our", False), ("story", True)],
            "Founded in 2021, Stanford Park Sports is growing across California through school enrichment programs, SPS Academy training, private coaching, and camps.",
            "founder-team-20261208", "Petr Ropek, founder of Stanford Park Sports, in the center with two SPS coaches",
            f'<a class="btn" href="contact.html">Partner with us {ARROW}</a><a class="btn btn--ghost" href="programs.html">Current programs</a>', caption="Petr Ropek · Founder, Stanford Park Sports")}

{sports_band(True)}

<section class="section" aria-labelledby="story-title">
  <div class="container story">
    <div class="reveal">
      <span class="eyebrow">Who we are</span>
      <h2 id="story-title" class="display h-lg" style="margin-top:18px">Built on <span class="outline">what sport teaches</span></h2>
    </div>
    <div class="story__body">
      <p class="story__big reveal">Sports can change lives, and not just by creating athletes, but by building <em>confident, disciplined and resilient</em> young people.</p>
      <p class="reveal">Our founder, Petr Ropek, grew up in Prague, Czech Republic. Through soccer and later basketball, he learned early that discipline, hard work and accountability could open doors that financial resources could not. Those lessons earned him the opportunity to move to the United States to play college basketball, and shaped the person he would become.</p>
      <p class="reveal">After graduating, Petr founded Stanford Park Sports to deliver professional sports programs to local schools. When funding cuts eliminated programs at some local school districts, families from underserved communities lost something their children loved and relied on. Seeing that firsthand made the mission clear: access to high-quality sports training should not depend on income or opportunity. That led to the Stanford Park Sports Foundation, a registered 501(c)(3) nonprofit.</p>
      <p class="reveal">Today we partner with 50+ schools and serve 1,000+ students every week, from TK through high school and across all skill levels, including public schools, underserved schools, low-income families and juvenile programs.</p>
      <p class="reveal"><strong>Growing opportunities across California.</strong> Our next chapter is bringing SPS to more communities, with plans to expand into Sacramento, Orange County, San Diego, Santa Cruz, and Santa Barbara. Through new school partnerships and local coaching teams, we aim to give more children access to the same quality coaching, positive experiences, and opportunities to grow through sports.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="approach-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Our approach</span>
        <h2 id="approach-title" class="display h-lg">Serious coaching. <span class="outline">Real growth.</span></h2>
      </div>
      <p class="lede">We train athletes seriously, but we focus on development over winning, because character, confidence and resilience matter far more than the scoreboard.</p>
    </div>
    <div class="impact" data-stagger="0.1">
      <article class="impact__card reveal"><div class="format__icon">{icon("clipboard", sw=1.8)}</div><h3>European-style coaching</h3><p>Our coaching emphasizes fundamentals, discipline and pushing beyond comfort zones.</p></article>
      <article class="impact__card reveal"><div class="format__icon">{icon("star", sw=1.8)}</div><h3>Development over winning</h3><p>Every session builds skills, confidence, teamwork and positive habits, for every level of player.</p></article>
      <article class="impact__card reveal"><div class="format__icon">{icon("grad", sw=1.8)}</div><h3>SPS Academy pathway</h3><p>For motivated athletes, higher-level SPS Academy programs offer serious training while still putting character first.</p></article>
    </div>
  </div>
</section>



<section class="section" style="padding-top:0" aria-labelledby="mission-title">
  <div class="container">
    <div class="mission on-dark reveal-scale">
      {icon("soccer", "mission__art", 0.6)}
      <span class="eyebrow" style="justify-content:center">Our mission</span>
      <h2 id="mission-title" class="display" style="margin-top:22px">Not every child will become a pro. <span class="outline">That’s not how we measure success.</span></h2>
      <p class="lede" style="margin:22px auto 0;text-align:center">Our goal is to help young people succeed in life by teaching the values sports naturally develop.</p>
      <ul class="values">
        <li>Hard work</li><li>Accountability</li><li>Teamwork</li><li>Self-belief</li>
      </ul>
      <p class="mission__vision"><strong>Our vision:</strong> every child in California and beyond has the opportunity to grow, compete and succeed through the power of sports.</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" id="offerings" aria-labelledby="offer-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Offerings</span>
        <h2 id="offer-title" class="display h-lg">What we <span class="outline">do</span></h2>
      </div>
      <p class="lede">Professional coaching, skill development, and fun—on campus and beyond.</p>
    </div>
    <div class="program-offerings" data-stagger="0.1">{offers}</div>
  </div>
</section>

<section class="section sports-wrap" aria-labelledby="aid-title">
  <div class="container intro">
    <div class="intro__media reveal">
      <div class="frame">{img("i3476", "Three smiling girls in Stanford Park Sports Foundation shirts", extra=' data-parallax="0.12"')}</div>
      <div class="tag"><strong>501(c)(3)</strong><span>Stanford Park Sports Foundation</span></div>
    </div>
    <div class="intro__copy">
      <span class="eyebrow reveal">Scholarships &amp; financial aid</span>
      <h2 id="aid-title" class="display h-lg reveal">No kid <span class="outline">sits out</span></h2>
      <p class="lede reveal">Through our nonprofit, the Stanford Park Sports Foundation, we offer scholarships and free programs to under-resourced families and schools. Our goal is to make sure every child can take part, whatever their financial circumstances.</p>
      <div class="btn-row reveal">
        <a class="btn" href="donate.html">Support the Foundation {icon("heart")}</a>
        <a class="btn btn--ghost" href="contact.html">Ask about aid</a>
      </div>
    </div>
  </div>
</section>

<section class="section" id="grow-with-sps" aria-labelledby="grow-sps-title" style="background:#f5ebdf;scroll-margin-top:100px">
  <div class="container" style="max-width:1050px"><span class="eyebrow">Grow With SPS</span><h2 id="grow-sps-title" class="display h-lg" style="margin:20px 0 28px">Bring SPS to<br><span style="color:#971719">your community.</span></h2><p class="lede">More communities. More opportunities to play.</p><p style="margin-top:20px">Our vision is to help more children access professional coaching, build confidence, and develop a lifelong love of sports. We’re building a California-wide youth sports platform, with plans to bring school programs to Sacramento, Orange County, San Diego, Santa Cruz, and Santa Barbara. We also plan to grow SPS Academy beyond the Peninsula into San Francisco and San Jose.</p><p style="margin-top:20px">We’re interested in connecting with potential partners who share our commitment to quality coaching and youth development, including those interested in expansion opportunities.</p><p style="margin-top:20px;font-weight:800">Interested in growing with us? Contact us to discuss our vision and potential opportunities.</p><a class="btn" href="/contact.html?interest=Growth%20and%20expansion%20opportunities" style="margin-top:28px">Explore Partnership Opportunities {ARROW}</a></div>
</section>

</main>
'''
    write("about.html", head("About Us | Stanford Park Youth Sports",
                             "Stanford Park Sports is expanding youth sports opportunities across California through school programs, training, and community partnerships.",
                             "about.html") + header("about.html") + body + footer())


# ================================================================= PROGRAMS
PROGRAM_LOGOS = {"Vale Verde Elementary": "school-valle-verde", "Addison Elementary": "school-25", "Lakeside": "school-27", "San Miguel": "school-15",
                 "Ponderosa": "school-11", "Bowman": "school-05", "Gabriela Mistral": "school-19",
                 "North Star Academy": "school-northstar", "Brittan Acres": "school-brittanacres"}


def program_logo(school):
    f = PROGRAM_LOGOS.get(school)
    if f and os.path.exists(os.path.join(IMG, "logos", f + ".webp")):
        return f'<span class="program__logo"><img src="assets/img/logos/{f}.webp" alt="{school} logo" loading="lazy"></span>'
    initials = "".join(w[0] for w in school.split()[:2]).upper()
    return f'<span class="program__logo program__logo--mono" aria-hidden="true">{initials}</span>'


def programs():
    counts = {}
    for p in PROGRAMS:
        counts[p[1]] = counts.get(p[1], 0) + 1
    labels = {"soccer": "Soccer", "basketball": "Basketball", "football": "Flag Football", "cheer": "Cheer", "run": "Run Club"}
    filt = f'<button class="filter" type="button" data-filter="all" aria-pressed="true">All <span class="count">{len(PROGRAMS)}</span></button>'
    for k in [k for k in ["soccer", "basketball", "football", "cheer", "run"] if counts.get(k)]:
        filt += f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{icon(k, sw=1.8)}{labels[k]} <span class="count">{counts.get(k, 0)}</span></button>'
    cards = ""
    for school, k, sport, day, dates, time, loc, note, price, reg in sorted(PROGRAMS, key=lambda program: program[0].casefold()):
        n = f'<p class="note">{note}</p>' if note else ""
        if reg.startswith("http"):
            reg_attrs = f'href="{reg}" target="_blank" rel="noopener"'
        else:
            reg_attrs = 'href="contact.html?role=Parent#form-title"'
        cards += f'''<article class="program reveal" data-sport="{k}">
        <div class="program__top"><span class="program__sport">{icon(k, sw=1.8)}{sport}</span></div>
        <div class="program__school">{program_logo(school)}<h3>{school}</h3></div>
        <dl>
          <div><dt>{icon("calendar")}<span class="sr-only">Day</span></dt><dd>{day} · {dates}</dd></div>
          <div><dt>{icon("clock")}<span class="sr-only">Time</span></dt><dd>{time}</dd></div>
          <div><dt>{icon("pin")}<span class="sr-only">Location</span></dt><dd>{loc}</dd></div>
        </dl>
        {n}
        <a class="btn btn--sm" {reg_attrs}>{"Ask about registration" if school == "Vale Verde Elementary" and not reg else "Register"} <span class="sr-only">for {school} {sport.replace("&amp;", "and")}</span>{ARROW}</a>
      </article>'''
    body = f'''<style>.programs-top{{position:relative;isolation:isolate;overflow:hidden}}.campus-backdrop{{position:absolute;inset:0 0 auto;width:100%;height:850px;color:#971719;opacity:.075;z-index:-1;pointer-events:none}}.programs-top>.container{{position:relative}}@media(max-width:700px){{.campus-backdrop{{height:1000px;opacity:.055}}}}</style><main id="main">
<section class="section programs-top" aria-labelledby="programs-title">
  <svg class="campus-backdrop" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<g transform="translate(390 40)"><path d="M0 340V150h170V90L410 0l240 90v60h170v190M170 150v190M650 150v190M170 90h480M350 340V220h120v120M410 220v120M-40 340h900"/><circle cx="410" cy="135" r="34"/><path d="M410 111v24l18 12M40 200h80v70H40ZM700 200h80v70h-80ZM220 190h70v70h-70ZM530 190h70v70h-70Z"/><path d="M80 200v70M40 235h80M740 200v70M700 235h80"/></g>
<g transform="translate(15 425) rotate(-7 250 170)"><rect x="0" y="0" width="540" height="330" rx="10"/><path d="M270 0v330M0 85h110v160H0M540 85H430v160h110M0 125h55v80H0M540 125h-55v80h55"/><circle cx="270" cy="165" r="57"/><path d="M110 115a65 65 0 0 1 0 100M430 115a65 65 0 0 0 0 100"/></g>
<g transform="translate(1020 450) rotate(8 250 160)"><rect width="540" height="330" rx="10"/><path d="M270 0v330M0 75h100v180H0M540 75H440v180h100M0 125h40v80H0M540 125h-40v80h40"/><circle cx="270" cy="165" r="58"/><circle cx="270" cy="165" r="4"/><path d="M-20 120h20v90h-20ZM540 120h20v90h-20Z"/></g>
<g transform="translate(610 430)"><rect width="300" height="420" rx="145"/><rect x="24" y="24" width="252" height="372" rx="121"/><rect x="48" y="48" width="204" height="324" rx="97"/><rect x="72" y="72" width="156" height="276" rx="73"/><path d="M0 210h72M0 235h72M0 260h72"/></g>
<g transform="translate(85 150)"><path d="M0 150V0h140v100H0M15 15h110v70H15ZM47 55h44v30H47M40 100h60l-12 42H52ZM46 115h48M50 130h40"/></g>
<g transform="translate(1360 170)"><circle r="60"/><path d="m0-27 26 19-10 31h-32L-26-8ZM0-60v33M57-18 26-8M35 49 16 23M-35 49-16 23M-57-18-26-8"/></g>
<g transform="translate(220 40) rotate(-15)"><circle r="45"/><path d="M-45 0h90M0-45v90M-31-32c40 10 40 54 0 64M31-32c-40 10-40 54 0 64"/></g>
<path d="M30 840h440M1150 860h420M570 360h400M50 360v-90M50 320c-65-5-60-65-32-79-23-50 42-73 55-32 55-9 60 69 10 78M1530 360v-40M1530 320c-65-5-60-65-32-79-23-50 42-73 55-32 55-9 60 69 10 78"/>
</g></svg>
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Programs</span>
        <h1 id="programs-title" class="display h-lg">On-Campus <span class="outline">Programs</span></h1>
      </div>
      <div style="border:2px solid #971719;border-radius:20px;padding:clamp(20px,3vw,32px);background:#fffdf8"><p class="lede">Find your child’s school, pick a sport and tap Register to save your spot.</p><a class="btn" style="margin-top:22px" href="contact.html">Add Your School</a></div>
    </div>
    <div style="display:grid;gap:10px;max-width:360px;margin-bottom:28px"><label for="campus-area" style="font-weight:800">Choose your location</label><select id="campus-area" style="padding:14px 16px;border:2px solid #971719;border-radius:12px;background:#fffdf8;color:#211616;font:inherit;font-weight:700"><option>Northern California</option><option>Sacramento</option><option>Orange County</option><option>San Diego</option><option>Santa Cruz</option><option>Santa Barbara</option></select></div>
    <div id="campus-northern-california">
    <p class="programs-note reveal">{icon("info")}<span><strong>Please note:</strong> This page lists schools that use our platform for registration. Most schools manage registration and payments through their own systems. If you don’t see your school listed, please check with your school’s administration or <a href="contact.html"><strong>contact us</strong></a>.</span></p>
    <div class="programs-grid" data-stagger="0.05">{cards}</div>
    </div><div id="campus-coming-soon" hidden style="background:#fffdf8;border:1px solid #eadbc7;border-radius:24px;padding:40px 28px;text-align:center" role="status"><h2 id="campus-location-title" style="font-size:1.8rem;color:#971719;font-weight:800"></h2><p id="campus-region-status" style="font-weight:800;margin:16px 0">Coming Soon</p><p id="campus-region-description">Interested in bringing SPS to your school? Connect with us about programs in your area.</p><a id="campus-area-contact" class="btn" href="contact.html" style="margin-top:24px">Bring SPS to your school {ARROW}</a></div>
    <style>#campus-northern-california[hidden],#campus-coming-soon[hidden]{{display:none}}</style><script>(()=>{{const select=document.getElementById('campus-area');select.addEventListener('change',()=>{{const bay=select.value==='Northern California';document.getElementById('campus-northern-california').hidden=!bay;document.getElementById('campus-coming-soon').hidden=bay;document.getElementById('campus-location-title').textContent=select.value;const available=['Sacramento','Orange County'].includes(select.value);document.getElementById('campus-region-status').textContent=available?'Programs Available':'Coming Soon';document.getElementById('campus-region-description').textContent=available?'SPS partners with schools in this area. Schools may manage registration through their own systems. Contact your school or our team for program details.':'Interested in bringing SPS to your school? Connect with us about programs in your area.';document.getElementById('campus-area-contact').childNodes[0].textContent=available?'Contact us ':'Bring SPS to your school ';document.getElementById('campus-area-contact').href='/contact.html?role=School&interest='+encodeURIComponent(select.value);}});const initial=new URLSearchParams(location.search).get('location');if(Array.from(select.options).some(o=>o.value===initial)){{select.value=initial;select.dispatchEvent(new Event('change'));}}}})();</script>
  </div>
</section>

{schools_marquee()}

{donate_band()}
</main>
'''
    write("programs.html", head("On-Campus Programs | Stanford Park Youth Sports",
                                "Find California school sports programs. View current schedules, registration, and upcoming SPS locations.",
                                "programs.html") + header("programs.html") + body + footer())


# ================================================================= SCHOOLS
def schools():
    step_html = step_cards()
    grid = "".join(f'<div class="school school--logo reveal">{logo_tile(n, name, "school__logo")}<span>{name if name != "Partner school" else ""}</span></div>' for n, name in LOGOS)
    trust = "".join(f'<li class="trust__item reveal"><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in SAFETY)
    faq = "".join(f'<details class="reveal"><summary>{q}<span class="plus">{icon("plus", sw=2.5)}</span></summary><div class="answer"><p>{a}</p></div></details>' for q, a in FAQ)
    body = f'''<main id="main">
{page_hero("Schools", [("Bring SPS to", False), ("your school.", True)],
            "Bring SPS to your school. Our trained coaches deliver sports programs built around your students, schedule, and campus. We’re connecting with schools across California.",
            "i1038", "Large group of students holding a Stanford Park Youth Sports banner on a school court",
            f'<a class="btn" href="contact.html">Request a program {ARROW}</a><a class="btn btn--ghost" href="programs.html">Current programs</a>')}

{sports_band(True)}

<section class="section steps-band on-dark" aria-labelledby="how-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">How it works</span>
      <h2 id="how-title" class="display h-lg">Up and running <span class="outline">in four steps</span></h2>
    </div>
    <div class="steps reveal-line" data-stagger="0.14">{step_html}</div>
    <div class="steps-cta reveal"><a class="btn btn--cream" href="contact.html">Contact us {ARROW}</a><span>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></div>
  </div>
</section>

<section class="section sports-wrap" aria-labelledby="safe-title">
  <div class="container trust">
    <figure class="trust__media reveal" style="margin:0">
      <div class="frame">{img("5098", "Coach guiding players through a drill on the school field")}</div>
      <figcaption>Active supervision, not passive care</figcaption>
    </figure>
    <div>
      <div class="section-head reveal" style="margin-bottom:32px">
        <span class="eyebrow">Safety &amp; supervision</span>
        <h2 id="safe-title" class="display h-lg">Peace of mind <span class="outline">for your team</span></h2>
      </div>
      <ol class="trust__list">{trust}</ol>
    </div>
  </div>
</section>


<section class="section" aria-labelledby="partner-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Partnerships</span>
        <h2 id="partner-title" class="display h-lg">Partnerships <span class="outline">built around you</span></h2>
      </div>
      <p class="lede">Whether you’re a school looking for on-campus programming, a nonprofit seeking collaboration or a company interested in community impact, we tailor partnerships to shared goals.</p>
    </div>
    <div class="plists" data-stagger="0.1">
      <div class="plist reveal"><h3>Who we partner with</h3><ul>
        <li>Public and private schools</li><li>School districts</li><li>Community and youth organizations</li><li>Cities and recreation departments</li><li>Mission-aligned companies and sponsors</li><li>Families and supportive individuals</li></ul></div>
      <div class="plist reveal"><h3>What partnership can look like</h3><ul>
        <li>On-campus sports programming</li><li>Program sponsorships or scholarships</li><li>Joint community initiatives</li><li>Equipment or facility support</li><li>Corporate volunteer engagement</li></ul></div>
      <div class="plist reveal"><h3>Why partner with us</h3><ul>
        <li>Proven, development-first sports programs</li><li>Professional, trained coaches</li><li>Experience serving underserved communities</li><li>Flexible, customized partnership models</li><li>A registered 501(c)(3) nonprofit</li></ul></div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="list-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Our partners</span>
        <h2 id="list-title" class="display h-lg">Trusted by <span class="outline">50+ schools</span></h2>
      </div>
      <p class="lede">A few of the schools where you’ll find us every week.</p>
    </div>
    <div class="school-grid" data-stagger="0.03">{grid}</div>
  </div>
</section>

<section class="section sports-wrap" aria-labelledby="faq-title">
  <div class="container">
    <div class="section-head section-head--center reveal">
      <span class="eyebrow">FAQ</span>
      <h2 id="faq-title" class="display h-lg">Questions, <span class="outline">answered</span></h2>
    </div>
    <div class="faq" data-stagger="0.05">{faq}</div>
  </div>
</section>

<section class="section" aria-labelledby="req-title">
  <div class="container">
    <div class="donate-band on-dark reveal-scale">
      {icon("school", "donate-band__art", 0.6)}
      <div class="donate-band__copy">
        <span class="eyebrow">We’re always adding schools</span>
        <h2 id="req-title" class="display h-lg">Want us at <span class="outline">your school?</span></h2>
        <p class="lede">Tell us a little about your campus and we’ll put together a program that fits.</p>
      </div>
      <div class="donate-band__side">
        <a class="btn btn--cream" href="contact.html">Request a program {ARROW}</a>
        <a class="pill-note" href="tel:{PHONE_TEL}">{icon("phone")} {PHONE_DISPLAY}</a>
      </div>
    </div>
  </div>
</section>
</main>
'''
    write("schools.html", head("For Schools | Stanford Park Youth Sports",
                               "Bring SPS to your school. Explore California school partnerships for after-school, recess, before-school and camp sports programs with trained coaches.",
                               "schools.html") + header("schools.html") + body + footer())


# ================================================================= DONATE
def donate():
    impact_examples = [("heart", "Equipment &amp; Coaching", "Give kids the tools and professional coaching to build skills, confidence, and a love for sports."), ("grad", "Scholarships", "Help make high-quality sports programs accessible to children whose families need financial support."), ("school", "Programs at More Schools", "Help bring sports, mentorship, and more opportunities to play to schools serving under-resourced families.")]
    tier_html = "".join(f'<article class="impact__card reveal"><div class="format__icon">{icon(ic, sw=1.8)}</div><h3>{title}</h3><p>{description}</p></article>' for ic, title, description in impact_examples)
    ways = [("heart", "Give online", "One-time or monthly, by card or bank, through our secure Donorbox page.", f'<a class="btn btn--sm" href="{DONATE_URL}">Donate now {icon("external")}</a>'),
            ("send", "Bank transfer", "ACH or wire transfer. Email us and we\u2019ll send instructions.", f'<a class="btn btn--sm btn--ghost" href="mailto:{EMAIL}?subject=Bank%20transfer%20donation">Email us</a>'),
            ("mail", "Mail a check", f"Payable to Stanford Park Sports Foundation, {ADDRESS}.", ""),
            ("users", "Sponsor a program", "Sponsor a child, a team or a whole school program, or fund scholarships for underserved youth.", f'<a class="btn btn--sm btn--ghost" href="mailto:{EMAIL}?subject=Sponsorship">Talk to us</a>'),
            ("star", "Spread the word", "Share our mission with your network, your school community or your company.", f'<a class="btn btn--sm btn--ghost" href="get-involved.html">Get involved</a>')]
    ways_html = "".join(f'''<article class="way reveal"><span class="way__icon">{icon(ic, sw=1.8)}</span><h3>{t}</h3><p>{d}</p>{btn}</article>''' for ic, t, d, btn in ways)
    impact = [("grad", "Scholarships", "Financial aid so kids from every background can join a program at their school."),
              ("heart", "Free programs", "Fully free sports programs for families and schools that need them most."),
              ("school", "More schools", "Bringing our programs to more schools serving under-resourced kids and families.")]
    cards = "".join(f'<article class="impact__card reveal"><div class="format__icon">{icon(ic, sw=1.8)}</div><h3>{t}</h3><p>{d}</p></article>' for ic, t, d in impact)
    body = f'''<main id="main">
{page_hero("Foundation", [("Give kids", False), ("the game", True)],
            f"Stanford Park Sports is run by the Stanford Park Sports Foundation, a registered 501(c)(3) nonprofit (EIN {EIN}). Your tax-deductible gift helps make sure every child can play.",
            "i3476", "Three smiling girls in Stanford Park Sports Foundation shirts",
            f'<a class="btn" href="{DONATE_URL}">Donate now {icon("heart")}</a><a class="btn btn--ghost" href="#ways">Other ways to give</a>')}

<section class="section" aria-labelledby="tiers-title" style="padding-top:clamp(24px,4vw,48px)">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Your impact</span>
        <h2 id="tiers-title" class="display h-lg">Every gift <span class="outline">gets kids playing</span></h2>
      </div>
      <p class="lede">Your generosity helps more children learn, grow, and belong through sports. Every gift makes a difference.</p>
    </div>
    <div class="impact" data-stagger="0.08">{tier_html}</div>
    <div style="margin-top:32px"><a class="btn" href="{DONATE_URL}">Donate Now</a><p style="margin-top:16px;max-width:800px">Your gift supports the foundation’s overall work, helping us respond where children and schools need us most.</p></div>
    <p class="match reveal">{icon("users")} <span><strong>Double your gift:</strong> many employers match donations to 501(c)(3) nonprofits. Check with your HR team.</span></p>
  </div>
</section>

<section class="section sports-wrap" id="ways" aria-labelledby="ways-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">Ways to give</span>
      <h2 id="ways-title" class="display h-lg">Give the way <span class="outline">that works for you</span></h2>
    </div>
    <div class="ways" data-stagger="0.1">{ways_html}</div>
    <div class="np-facts reveal">
      <div><small>Legal name</small><strong>Stanford Park Sports Foundation</strong></div>
      <div><small>Tax status</small><strong>501(c)(3) nonprofit</strong></div>
      <div><small>Federal Tax ID (EIN)</small><strong>{EIN}</strong></div>
      <div><small>Mailing address</small><strong>{ADDRESS}</strong></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="impact-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div style="display:grid;gap:18px">
        <span class="eyebrow">Where your gift goes</span>
        <h2 id="impact-title" class="display h-lg">No kid <span class="outline">sits out</span></h2>
      </div>
      <p class="lede">Financial circumstances should never decide who gets to play. The Foundation closes that gap.</p>
    </div>
    <div class="impact" data-stagger="0.1">{cards}</div>
  </div>
</section>

<section class="section sports-wrap" aria-labelledby="why-title">
  <div class="container intro">
    <div class="intro__media reveal">
      <div class="frame">{img("i7367", "Students and coaches in front of the Stanford Park Sports Foundation bus", extra=' data-parallax="0.12"')}</div>
      <div class="tag"><strong>501(c)(3)</strong><span>EIN {EIN} · Tax-deductible</span></div>
    </div>
    <div class="intro__copy">
      <span class="eyebrow reveal">One organization</span>
      <h2 id="why-title" class="display h-lg reveal">More than a game. <span class="outline">A team.</span></h2>
      <p class="lede reveal">Stanford Park Sports and the Stanford Park Sports Foundation are one team. The same coaches and programs you see at 50+ California schools are run by a nonprofit whose mission is to help every child stay active, build confidence and love sports.</p>
      <ul class="checks reveal">
        <li>{icon("check", sw=3)} Registered 501(c)(3) nonprofit organization</li>
        <li>{icon("check", sw=3)} Scholarships and free programs for families who need them</li>
        <li>{icon("check", sw=3)} Expanding to more schools serving under-resourced kids</li>
      </ul>
      <div class="btn-row reveal"><a class="btn" href="{DONATE_URL}">Donate to the Foundation {icon("external")}</a></div>
    </div>
  </div>
</section>
</main>
'''
    write("donate.html", head("Donate | Stanford Park Sports Foundation, a 501(c)(3) Nonprofit",
                              f"Support the Stanford Park Sports Foundation, a registered 501(c)(3) nonprofit (EIN {EIN}) bringing sports programs to 50+ California schools. Donations are tax-deductible.",
                              "donate.html") + header("donate.html") + body + footer())


# ================================================================= GET INVOLVED
def get_involved():
    roles = [("coach", "clipboard", "Coach", "Coach applicant",
              ["Coaches are the heart of the Stanford Park Sports Foundation. Each season, our coaches mentor and inspire young athletes while leading them through structured, development-focused programs.",
               "You don\u2019t need to be a former professional athlete. What matters most is a positive attitude, a passion for working with kids and a commitment to helping them grow. We provide training, curriculum and ongoing support."],
              "Apply to coach", "5220", "Stanford Park Sports coach with a whistle"),
             ("volunteer", "heart", "Volunteer", "Volunteer",
              ["Volunteers make our programs possible: assisting coaches, supporting practices and helping with events, camps and program operations.",
               "No sports experience is required, just a willingness to help and support kids. Whether you can give one hour or a full season, your time makes a real difference."],
              "Volunteer with us", "i3476", "Smiling girls in Stanford Park Sports Foundation shirts"),
             ("supporter", "star", "Supporter", None,
              ["Supporters make our mission possible. Your support funds coaching, equipment, scholarships and programs in underserved communities.",
               "Make a one-time or recurring donation, sponsor a child, team or program, support scholarships, or share our mission with your network. You don\u2019t need to be on the court to change a child\u2019s life."],
              "Donate now", "i7367", "Students and coaches in front of the Stanford Park Sports Foundation bus")]
    cards = ""
    for i, (rid, ic, title, role, paras, cta, photo, alt) in enumerate(roles):
        href = f"contact.html?role={role.replace(' ', '+')}#form-title" if role else DONATE_URL
        ext = '' if role else ' target="_blank" rel="noopener"'
        ps = "".join(f'<p>{p}</p>' for p in paras)
        cards += f'''<article class="gi-card{" gi-card--mnophoto" if i else ""} reveal" id="{rid}" aria-labelledby="gi-{rid}">
      <div class="gi-card__photo">{img(photo, alt, sizes="(max-width: 960px) 100vw, 33vw")}</div>
      <div class="gi-card__body">
        <span class="gi-card__kicker"><span class="way__icon">{icon(ic, sw=1.8)}</span>Get involved as a</span>
        <h2 id="gi-{rid}" class="display">{title}</h2>
        {ps}
        <a class="btn" href="{href}"{ext}>{cta} {ARROW}</a>
      </div>
    </article>'''
    body = f'''<main id="main">
{page_hero("Get involved", [("Join", False), ("the team", True)],
            "Coaches, volunteers and supporters make it possible for more kids to grow, compete and succeed through sports. Find the way that fits you.",
            "i1038", "Big group of students holding a Stanford Park Youth Sports banner")}
<section class="section" style="padding-top:0" aria-label="Ways to get involved"><div class="container gi-cards" data-stagger="0.1">{cards}</div></section>
{donate_band()}
</main>
'''
    write("get-involved.html", head("Get Involved | Coach, Volunteer or Support Stanford Park Sports",
                                    "Coach, volunteer or support the Stanford Park Sports Foundation, a 501(c)(3) nonprofit bringing sports programs to 50+ California schools.",
                                    "get-involved.html") + header("get-involved.html") + body + footer())


# ================================================================= CONTACT
def contact():
    body = f'''<main id="main">
{page_hero("Contact", [("Let’s", False), ("talk", True)],
            "Find the right program, bring SPS to your school, or help us grow into a new community. Connect with our team about training, partnerships, and expansion opportunities.",
            "giving-banner", "Stanford Park Sports athletes and coaches together with their banner on an outdoor court", mphoto="giving-banner", msmall=True)}

<section class="section" style="padding-top:clamp(24px,4vw,48px)" aria-labelledby="form-title">
  <div class="container contact-grid">
    <div class="form-card reveal">
      <!-- To receive messages without opening the visitor's email app, create a free form at formspree.io
           and add its URL here: data-endpoint="https://formspree.io/f/XXXXXXX" -->
      <form class="form" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-contact data-endpoint="/" novalidate>
        <input type="hidden" name="form-name" value="contact"><p hidden><label>Don’t fill this out: <input name="bot-field"></label></p>
        <div>
          <h2 id="form-title" class="display h-md">Start the conversation</h2>
          <p style="color:var(--muted);margin-top:8px">We usually reply within one business day.</p>
        </div>
        <fieldset class="field">
          <legend style="display:block;width:100%;max-width:none;white-space:nowrap;float:left;margin-bottom:8px">Tell us who you are</legend>
          <div class="seg">
            <label><input type="radio" name="role" value="School" checked><span>School</span></label>
            <label><input type="radio" name="role" value="Parent"><span>Parent</span></label>
            <label><input type="radio" name="role" value="Coach applicant"><span>Coach</span></label>
            <label><input type="radio" name="role" value="Volunteer"><span>Volunteer</span></label>
            <label><input type="radio" name="role" value="Partner organization"><span>Partner</span></label>
            <label><input type="radio" name="role" value="Expansion partner"><span>Expansion partner</span></label>
            <label><input type="radio" name="role" value="Other"><span>Other</span></label>
          </div>
        </fieldset>
        <div class="field"><label for="f-interest">What would you like to discuss?</label><select id="f-interest" name="interest"><option value="">Choose a topic</option><option>School programs</option><option>SPS Academy training</option><option>Private training and camps</option><option>Coaching and volunteering</option><option>Foundation and donations</option><option>Partnerships</option><option>Expansion opportunities</option><option>Other</option></select></div>
        <div class="form-row">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="e-name"><span class="error" id="e-name">Please enter your name.</span></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><span class="error" id="e-email">Please enter a valid email.</span></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-school">School or organization <span class="opt">(optional)</span></label><input id="f-school" name="school" autocomplete="organization"></div>
        </div>
        <div class="field"><label for="f-area">Area</label><select id="f-area" name="area" required><option value="" disabled selected>Choose your area</option><option value="Northern California">Northern California</option><option value="Peninsula">Peninsula</option><option value="San Francisco">San Francisco · Coming Soon</option><option value="San Jose">San Jose · Coming Soon</option><option value="Sacramento">Sacramento</option><option value="Orange County">Orange County</option><option value="San Diego">San Diego · Coming Soon</option><option value="Santa Cruz">Santa Cruz · Coming Soon</option><option value="Santa Barbara">Santa Barbara · Coming Soon</option></select></div>
        <div class="field"><label for="f-msg">How can we help?</label><textarea id="f-msg" name="message" placeholder="Share your goals, questions, and any relevant program or partnership details." required aria-describedby="e-msg"></textarea><span class="error" id="e-msg">Please add a short message.</span></div>
        <button class="btn" type="submit" style="justify-self:start"><span>Send message</span>{icon("send")}</button>
      </form>
      <div class="form-success" tabindex="-1" role="status">
        <div class="tick">{icon("check", sw=3)}</div>
        <h2 class="display h-md">Thanks!</h2>
        <p class="lede" style="text-align:center">Your message is on its way. We’ll get back to you soon.</p>
      </div>
    </div>
    <div class="info-cards" data-stagger="0.1">
      <a class="info-card reveal" href="mailto:{EMAIL}"><span class="ic">{icon("mail")}</span><span><small>Email</small><strong>{EMAIL}</strong></span></a>
      <a class="info-card reveal" href="tel:{PHONE_TEL}"><span class="ic">{icon("phone")}</span><span><small>Phone</small><strong>{PHONE_DISPLAY}</strong></span></a>
      <div class="form-card" style="background:#971719;color:#fffdf8;padding:28px"><span class="eyebrow" style="color:inherit">Grow With SPS</span><h3 style="font-size:1.6rem;margin:16px 0;font-weight:800">Bring SPS to your community.</h3><p>Share our passion for youth sports? Let’s discuss partnerships and expansion opportunities.</p><p style="margin-top:16px">Tell us where you’d like to grow, your background, and what interests you about SPS.</p><a class="btn" style="background:#fffdf8;color:#971719;margin-top:24px" href="/contact.html?interest=Expansion#form-title">Discuss expanding SPS {ARROW}</a></div>
    </div>
  </div>
</section>
<script>(()=>{{const params=new URLSearchParams(location.search);const interest=params.get('interest')||'';if(/franchis|growth|expan/i.test(interest)){{document.getElementById('f-interest').value='Expansion opportunities';document.querySelector('input[name="role"][value="Expansion partner"]').checked=true;}}else if(/San Francisco|San Jose/i.test(interest)){{document.getElementById('f-area').value=interest;document.getElementById('f-interest').value='SPS Academy training';}}}})();</script>

{donate_band()}
</main>
'''
    write("contact.html", head("Contact | Stanford Park Youth Sports",
                               "Contact Stanford Park Sports about training, school programs, partnerships, and expansion opportunities. info@stanfordparksports.com · (650) 785-9029.",
                               "contact.html") + header("contact.html") + body + footer())


# ---------------------------------------------------------------- favicon
def favicon():
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#8e1316"/>'
           '<g transform="translate(4 4)" fill="none" stroke="#fbf5ec" stroke-width="1.8" stroke-linecap="round">'
           + SPORT["basketball"] + '</g></svg>')
    with open(os.path.join(IMG, "favicon.svg"), "w") as f:
        f.write(svg)



# ================================================= ATHLETIC PERFORMANCE
def athletic_performance():
    page = "academy/athletic-performance"
    highlights = ["Speed and acceleration training", "Agility and footwork development", "Strength and conditioning", "Running mechanics and endurance", "Balance, coordination, and injury-prevention fundamentals", "Athletic confidence and discipline"]
    highlight_html = "".join(f'<li><span class="ap-number">0{i + 1}</span><h3>{text}</h3>{icon("check")}</li>' for i, text in enumerate(highlights))
    facts = [("Who can join", "Boys &amp; girls · K–8th grade"), ("Session", "90 minutes"), ("Duration", "Winter season · January 9–March 13, 2027"), ("Location", "The Riekes Center · 3455 Edison Way, Menlo Park, CA 94025"), ("Schedule", "Saturdays · 3:00–4:30 PM"), ("Head Coach", "Coach Bryce"), ("Price", "$700.00")]
    fact_html = "".join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for label, value in facts)
    body = f'''<main id="main" class="ap-page">
<section class="ap-hero" aria-labelledby="ap-title">
  <svg class="ap-athletics-bg" viewBox="0 0 1600 1500" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2"><g transform="translate(-230 230) rotate(-22 500 500)"><rect x="0" y="0" width="1000" height="1250" rx="480"/><rect x="34" y="34" width="932" height="1182" rx="446"/><rect x="68" y="68" width="864" height="1114" rx="412"/><rect x="102" y="102" width="796" height="1046" rx="378"/><rect x="136" y="136" width="728" height="978" rx="344"/><path d="M0 550h136M0 585h136M0 620h136"/></g><g transform="translate(1260 180) rotate(25)"><path d="M-85 0H85M-85-42v84M-105-28v56M85-42v84M105-28v56" stroke-width="12" stroke-linecap="round"/></g><g transform="translate(1110 1050) rotate(-18)"><circle cx="0" cy="-85" r="24"/><path d="m0-50-34 65 65 40-8 75M-34 15-85 65h-60M-10-32l65 32 52-18" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g><g transform="translate(1450 650)"><path d="m-60 60 30-75 35 28 20-70 38 25 28-66" stroke-width="7" stroke-linecap="round"/><path d="m60-105 33-2-2 33" stroke-width="7" stroke-linecap="round"/></g></g></svg>
  <div class="ap-energy" aria-hidden="true"><svg viewBox="0 0 100 100"><path d="M20 78c-8-12-7-26-3-40l6-21 17 2 4 15-12 5-2 16c8-10 21-12 31-6 5-9 18-9 24 1 7 12 3 26-9 32-19 9-42 7-56-4Z"/><path d="m24 18 5 12 13 3M30 56l5 12M60 50l-4 12"/></svg><svg viewBox="0 0 100 100"><path d="M14 82h22V61h22V40h22V18M63 34l17-17 17 17"/></svg><svg viewBox="0 0 100 100"><path d="M29 50h42M17 31v38h12V31ZM71 31v38h12V31ZM8 40v20M92 40v20"/></svg></div>
  <div class="container ap-hero__grid">
    <div class="ap-hero__copy">
      <span class="eyebrow">Stanford Park Sports · Academy</span>
      <h1 id="ap-title" class="display"><span>Strength &amp; Conditioning</span></h1>
      <p class="ap-season" style="color:#971719;font-size:clamp(1rem,1.5vw,1.3rem);font-weight:800;margin:0">Winter season · January 9–March 13, 2027</p>
      <p class="ap-subtitle" style="color:#000;font-weight:800">Speed • Strength • Balance • Confidence</p>
      <div class="ap-hero__tags"><span>Boys &amp; girls · K–8th grade</span><span>90 minutes</span><span>Great facilities</span></div>
      <p class="lede" style="color:#000;font-weight:800">Consistent training. Measurable progress.</p>
      <p>Build speed, strength, balance, and coordination with professional coaching tailored to your child’s age and ability. Athletes of all experience levels develop proper technique and confidence for every sport.</p>
      <p>Weekly training and monthly assessments help families see their child’s progress. Our K–8th grade program builds movement fundamentals that matter for life—from childhood through adulthood.</p>
      <a class="btn" href="https://form.fillout.com/t/5ZEUNPH6Caus">Register now {ARROW}</a>
    </div>
    <div class="sc-collage"><aside class="assessment-sign" aria-label="Monthly athlete assessments" style="background:#971719;color:#fffdf8;border:2px solid #fffdf8;border-radius:16px;padding:24px 28px;margin-bottom:28px;box-shadow:0 0 0 2px #971719,6px 7px 0 #eadfd3,0 14px 30px #34101018"><p style="font-size:clamp(1.15rem,2vw,1.5rem);font-weight:800;margin:0 0 7px;color:inherit">Monthly assessments. Real progress.</p><p style="font-size:.98rem;line-height:1.55;margin:0;color:inherit">Every child assessed monthly, with results and progress recorded over time.</p></aside><div class="sc-collage__grid"><figure>{img("sc7384", "Young athletes smiling together during training", eager=True)}</figure><figure>{img("sc7400", "Coach and young athletes practicing core strength together")}</figure><figure>{img("athletic7595-20261210", "Coach guiding young athletes through lunge exercises", extra=' style="object-position:50% 100%"')}</figure><figure>{img("sc6438", "Young athlete practicing coordination over training obstacles")}</figure><figure>{img("basket6161", "Coach demonstrating movement technique to young athletes")}</figure></div><p class="sc-collage__caption">Stronger with every move.</p></div>
    <script>
    (()=>{{
      const copy=document.querySelector('.ap-hero__copy'), photos=document.querySelector('.sc-collage__grid');
      function alignPhotos(){{
        photos.style.width='min(100%,500px)';
        if(matchMedia('(max-width:960px)').matches)return;
        const target=copy.querySelector('.btn').getBoundingClientRect().bottom;
        let low=40, high=Math.min(500,photos.parentElement.clientWidth-20);
        for(let i=0;i<18;i++){{
          const width=(low+high)/2;
          photos.style.width=width+'px';
          const bottom=Math.max(...Array.from(photos.querySelectorAll('figure')).map(e=>e.getBoundingClientRect().bottom));
          if(bottom>target)high=width;else low=width;
        }}
      }}
      new ResizeObserver(alignPhotos).observe(copy);
      window.addEventListener('resize',alignPhotos);
      document.fonts.ready.then(alignPhotos);
      window.addEventListener('load',alignPhotos);
    }})();
    </script>
    <style>.ap-hero{{position:relative;isolation:isolate;overflow:hidden;background:#fbf6ee}}.ap-energy{{position:absolute;left:47%;top:390px;display:grid;gap:72px;z-index:0;pointer-events:none;width:clamp(48px,5vw,76px);color:#971719;opacity:.16}}.ap-energy svg{{width:100%;height:auto;fill:none;stroke:currentColor;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}}.ap-energy svg:first-child{{transform:rotate(-12deg)}}.ap-energy svg:last-child{{transform:rotate(-20deg)}}@media(max-width:960px){{.ap-energy{{display:none}}}}.ap-athletics-bg{{position:absolute;inset:0;width:100%;height:100%;color:#971719;opacity:.075;z-index:-1;pointer-events:none}}.ap-hero__grid{{position:relative}}.ap-registration .btn{{background:#fffdf8;color:#971719;border:2px solid #fffdf8;min-height:76px;width:min(100%,420px);padding:22px 36px;font-size:1.25rem;font-weight:800;border-radius:14px;box-shadow:0 6px 0 #5e1012,0 12px 28px #34101030}}.ap-registration .btn:hover{{background:#f5ebdf;color:#761214;transform:translateY(-3px)}}.ap-registration .btn:focus-visible{{outline:3px solid #fffdf8;outline-offset:6px}}.assessment-sign{{position:relative;animation:assessment-float 4s ease-in-out infinite}}.assessment-sign::before,.assessment-sign::after{{content:"➜";position:absolute;top:50%;font-size:38px;line-height:1;color:#971719;pointer-events:none}}.assessment-sign::before{{left:-46px;transform:translateY(-50%) rotate(-12deg)}}.assessment-sign::after{{right:-46px;transform:translateY(-50%) rotate(192deg)}}@media(max-width:700px){{.assessment-sign::before,.assessment-sign::after{{font-size:28px;top:-22px}}.assessment-sign::before{{left:12px;transform:rotate(55deg)}}.assessment-sign::after{{right:12px;transform:rotate(125deg)}}}}@keyframes assessment-float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}@media(prefers-reduced-motion:reduce){{.assessment-sign{{animation:none}}}}.ap-hero__grid{{align-items:start}}.sc-collage{{align-self:start;width:100%;padding:10px;margin-top:28px}}.sc-collage .assessment-sign{{margin:0 22px 36px}}.sc-collage__grid{{width:min(100%,500px);margin-inline:auto;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}.sc-collage figure{{margin:0;overflow:hidden;aspect-ratio:4/3;border:5px solid #fffdf8;border-radius:18px;box-shadow:0 8px 24px #34101020;transform:rotate(2deg)}}.sc-collage figure:first-child{{grid-column:1/-1;aspect-ratio:5/4;border-color:#971719;border-radius:60px 18px 18px 18px;transform:rotate(-2deg)}}.sc-collage figure:nth-child(4){{transform:rotate(-2deg)}}.sc-collage img{{width:100%;height:100%;object-fit:cover;display:block}}.sc-collage figure:first-child img{{object-position:50% 65%}}.sc-collage figure:nth-child(2) img{{object-position:50% 40%;transform:scale(1.08);transform-origin:50% 40%}}.sc-collage__caption{{font-weight:800;color:#971719;text-align:center;margin:20px 0 0}}@media(max-width:600px){{.sc-collage{{padding:8px}}.sc-collage__grid{{gap:9px}}.sc-collage figure{{border-width:3px}}}}</style>
  </div>
</section>


<div class="ap-stripe" aria-hidden="true" style="font-style:italic;font-weight:900">Faster. Stronger. More confident.</div>

<section class="section" aria-labelledby="ap-details-title">
  <div class="container ap-details"><div><span class="eyebrow">The program at a glance</span><h2 id="ap-details-title" class="display h-lg">Show up.<br><span class="outline">Build better.</span></h2><p class="lede">One focused session each week, designed for growing athletes.</p><p class="ap-details__description">Each session includes structured sprint mechanics, footwork drills, balance and coordination training, core stability exercises, and age-appropriate strength and mobility work. Coaches emphasize proper technique and progressive development to help each athlete build a strong foundation and improve overall athletic performance.</p><a class="btn" style="margin-top:24px" href="https://form.fillout.com/t/5ZEUNPH6Caus">Register now {ARROW}</a></div><dl class="ap-facts">{fact_html}</dl></div>
</section>
<section class="section ap-coach" aria-labelledby="ap-coach-title">
  <div class="container ap-coach__grid">
    <div class="ap-coach__photo">{img("coach-bryce-portrait", "Coach Bryce, Stanford Park Sports coach", sizes="(max-width: 960px) 100vw, 40vw")}</div>
    <div><span class="eyebrow">Meet your head coach</span><h2 id="ap-coach-title" class="display h-lg">Coach <span class="outline">Bryce</span></h2><p class="lede">Head Coach · Strength &amp; Conditioning</p><p style="font-weight:800;color:#971719;margin:20px 0">10 years of coaching experience · College, high school &amp; elementary<br>4+ years with Stanford Park Sports</p><div class="ap-coach__bio"><p>Dedicated, determined, and disciplined, Coach Bryce teaches movement and strength through bodyweight training. His approach brings together movement quality, injury prevention, and time-tested training methods to develop sustainable strength and support lifelong athletic performance.</p><p style="margin-top:24px">Bryce has built a strong reputation among the families he coaches. He helps athletes develop the technique, discipline, and confidence to grow in sports and in life.</p></div></div>
  </div>
</section>
<section class="section ap-training" aria-labelledby="ap-training-title">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Program highlights</span><h2 id="ap-training-title" class="display h-lg">Train with <span class="outline">purpose.</span></h2></div>
    <div class="ap-training__grid"><ul class="ap-highlights">{highlight_html}</ul>
      <div class="ap-training__photos">
        {img("sc6438", "SPS Academy athlete practicing coordination over training obstacles")}
        {img("athletic7566-20261210", "Coach supporting an athlete practicing a wall handstand", extra=' style="height:auto;aspect-ratio:auto;object-fit:contain"')}
        <p>Fundamental movement. Positive coaching. Confidence that carries into every game.</p>
      </div>
    </div>
  </div>
</section>


<section class="section ap-registration" id="registration" aria-labelledby="ap-registration-title">
  <div class="container"><span class="eyebrow">Your next step starts here</span><h2 id="ap-registration-title" class="display h-lg">Register<br><span>Now</span></h2><p>Ready to build strength, coordination, and confidence? Complete the registration form to join us.</p><p class="ap-registration__schedule">Winter season · January 9–March 13, 2027<br>Saturdays · 3:00–4:30 PM<br>The Riekes Center · 3455 Edison Way, Menlo Park, CA 94025</p><a class="btn" href="https://form.fillout.com/t/5ZEUNPH6Caus">Register now {ARROW}</a></div>
</section>
<section class="section" aria-labelledby="ap-foundation">
  <div class="container ap-intro">
    <div><span class="eyebrow">Built for every sport</span><h2 id="ap-foundation" class="display h-lg">The foundation<br>for <span class="outline">what’s next.</span></h2></div>
    <div class="ap-prose">
      <p>Strength &amp; Conditioning is designed to help young athletes become faster, stronger, more explosive, and more confident. Our training focuses on developing fundamental athletic abilities that translate into improved performance across all sports, including basketball, soccer, football, volleyball, and more.</p>
      <p>Led by experienced coaches, our program combines speed development, running mechanics, agility drills, coordination, endurance, and age-appropriate strength and conditioning in a positive and motivating environment.</p>
      <p>Whether your child is looking to improve their athletic performance or simply develop a stronger foundation for sports, Strength &amp; Conditioning provides professional training to help every athlete reach their potential.</p>
    </div>
  </div>
</section>
<section class="section" aria-labelledby="sc-support-title" style="background:#f5ebdf;text-align:center">
  <div class="container" style="max-width:800px">
    <span class="eyebrow">Support our foundation</span>
    <h2 id="sc-support-title" class="display h-lg">Like what<br><span style="color:#971719">we’re doing?</span></h2>
    <p class="lede" style="margin:24px auto 30px;max-width:50ch">Help more children experience the benefits of sports. Your donation supports the Stanford Park Sports Foundation’s work to expand access to coaching, equipment, and opportunities to play.</p>
    <a class="btn" href="https://stanfordparksports.com/help-more-kids-play#payment">Donate to our foundation {ARROW}</a>
  </div>
</section>
</main>'''
    write("academy/athletic-performance/index.html", head("Strength &amp; Conditioning | Stanford Park Sports", "Speed, strength, agility and conditioning for boys and girls in K–8th grade. Winter season January 9–March 13, 2027, with 90-minute Saturday sessions led by Coach Bryce at The Riekes Center · 3455 Edison Way, Menlo Park, CA 94025.", page) + header(page) + body + footer())


def academy_basketball():
    page = "academy/basketball"
    body = f'''<main id="main" class="academy-hub"><section class="academy-welcome"><div class="container academy-welcome__grid"><div><span class="eyebrow">SPS Academy · Boys &amp; girls · TK–8th grade</span><h1 class="display">Basketball.<br><span>Build your game.</span></h1><p class="lede">Training every Sunday &amp; Monday.</p><p>Friendly, professional coaching for beginners and advanced players. Learn and refine dribbling, passing, shooting, footwork, and game understanding through purposeful practice and fun game play.</p><p>We help players build confidence, work together, and learn to compete with effort and sportsmanship. Open to families from every school.</p><a class="btn" href="#basketball-details">Program information</a></div><figure class="academy-collage__main">{img("i5196", "Young basketball players smiling with their coach", eager=True)}</figure></div></section><section class="section" id="basketball-details"><div class="container"><span class="eyebrow">Choose your basketball day</span><h2 class="display h-lg">Two days.<br><span class="outline">Your choice.</span></h2><p class="lede">Monday and Sunday sessions have their own locations and times. Select a day to see its program details.</p><div class="home-academy__grid"><article class="form-card"><h3 style="font-size:clamp(1.5rem,2.4vw,2rem);font-weight:800">Monday Basketball</h3><p>Mondays · 5:00–6:00 PM<br>The Riekes Center<br>Winter season · January 11–March 15, 2027</p><a class="btn" href="/academy/basketball/monday/">View Monday training</a></article><article class="form-card"><h3 style="font-size:clamp(1.5rem,2.4vw,2rem);font-weight:800">Sunday Basketball</h3><p>Sundays · 3:00–4:30 PM<br>The Arrillaga Gym<br>Season: Every Sunday. All Year Long (No training 12/27, 1/3)</p><a class="btn" href="/academy/basketball/sunday/">View Sunday training</a></article></div></div></section></main>'''
    write("academy/basketball/index.html", head("Basketball | SPS Academy", "Friendly basketball training for boys and girls in TK–8th grade. Build fundamentals and confidence with professional coaching.", page) + header(page) + body + footer())

def basketball_sessions():
    for slug, day in [("monday", "Monday"), ("sunday", "Sunday")]:
        page = f"academy/basketball/{slug}"
        time = "5:00–6:00 PM" if slug == "monday" else "3:00–4:30 PM"
        location = "The Riekes Center<br>3455 Edison Way, Menlo Park, CA 94025" if slug == "monday" else "The Arrillaga Gym<br>600 Alma St, Menlo Park, CA 94025"
        season = '<p style="color:#971719;font-weight:800">Winter season · January 11–March 15, 2027</p>' if slug == 'monday' else ''
        extra = '<div><dt>Duration</dt><dd>Winter Season · January 11–March 15, 2027</dd></div><div><dt>Price</dt><dd>$600.00 per season</dd></div>' if slug == 'monday' else '<div><dt>Season</dt><dd>Every Sunday. All Year Long (No training 12/27, 1/3)</dd></div><div><dt>Price</dt><dd>$60 per child</dd></div>'
        session_description = '<strong>60 minutes of basketball training</strong> focused on lay-ups, shooting form, passing, dribbling, and game situations to build skills and confidence on the court.' if slug == 'monday' else '<strong>60 minutes of focused skill development</strong>—dribbling, shooting, finishing around the rim, and defense—followed by <strong>30 minutes of live scrimmages</strong> to help players build confidence while competing.'
        registration = "https://form.fillout.com/t/tDDiLRwQ12us" if slug == "monday" else "https://form.fillout.com/t/28eNPEpcvjus"
        body = f'''<style>.basketball-mosaic{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;width:100%;align-self:center;padding:12px 5px;position:relative}}.basketball-mosaic:before{{content:"";position:absolute;inset:8% -12px 5%;background:#9517190a;border-radius:45% 30% 40% 20%;transform:rotate(-4deg);z-index:-1}}.basketball-mosaic figure{{grid-column:span 3;margin:0;overflow:hidden;border:5px solid #fffdf8;border-radius:16px;box-shadow:0 8px 24px #34101020;aspect-ratio:4/3;transform:rotate(-2deg)}}.basketball-mosaic figure:first-child{{grid-column:span 4;grid-row:span 2;aspect-ratio:auto;border-radius:60px 18px 18px 18px;transform:rotate(-2deg);border-bottom:8px solid #971719}}.basketball-mosaic figure:nth-child(2),.basketball-mosaic figure:nth-child(3){{grid-column:span 2;aspect-ratio:1;transform:rotate(3deg)}}.basketball-mosaic figure:nth-child(5){{transform:rotate(2deg)}}.basketball-mosaic figure:last-child{{grid-column:1/-1;aspect-ratio:16/9;transform:rotate(-1deg);border-bottom:8px solid #971719}}.basketball-mosaic figure:first-child,.basketball-mosaic figure:last-child{{border-color:#971719}}.basketball-mosaic img{{width:100%;height:100%;object-fit:cover;display:block}}.basketball-mosaic figure:nth-child(2) img{{object-position:50% 65%}}.basketball-mosaic figure:nth-child(5) img{{object-position:55% 65%}}.basketball-mosaic figure:last-child img{{object-position:50% 65%}}@media(max-width:600px){{.basketball-mosaic{{gap:8px;padding:8px 4px}}.basketball-mosaic figure{{border-width:3px;border-radius:12px}}.basketball-mosaic figure:first-child{{border-radius:35px 12px 12px 12px}}}}</style><main id="main" class="academy-hub"><section class="academy-welcome"><div class="container academy-welcome__grid"><div><span class="eyebrow">SPS Academy · Boys &amp; girls · K–8th grade</span><h1 class="display">{day}<br><span>Basketball.</span></h1>{season}<p class="lede">Build your skills. Enjoy the game.</p><p>Our {day} Training program helps boys and girls in K–8th grade sharpen their skills and grow their love for the game.</p><p>Each session includes {session_description}</p><dl class="academy-card-details"><div><dt>Day</dt><dd>{day}s</dd></div><div><dt>Time</dt><dd>{time}</dd></div><div><dt>Location</dt><dd>{location}</dd></div>{extra}</dl><div class="btn-row"><a class="btn" href="{registration}">Register for {day} basketball</a><a class="btn btn--ghost" href="/academy/basketball/">Choose another day</a></div></div><div class="basketball-mosaic" aria-label="Basketball training photo collage"><figure>{img("i5196", "Young basketball players smiling with their coach", eager=True)}</figure><figure>{img("basket6446", "Players practicing dribbling and defense")}</figure><figure>{img("basket6161", "A coach demonstrating basketball skills to a small group")}</figure><figure>{img("basket5206", "Stanford Park Sports basketball coaches together in the gym")}</figure><figure>{img("basket8465", "Young basketball players competing with the ball")}</figure><figure>{img("basket6941", "Basketball players and coaches celebrating together as a team")}</figure></div></div></section></main>'''
        write(f"academy/basketball/{slug}/index.html", head(f"{day} Basketball | SPS Academy", f"{day} basketball training for boys and girls in K–8th grade. View the schedule, location and registration details.", page) + header(page) + body + footer())

def academy_soccer():
    page = "academy/soccer"
    body = f'''<main id="main" class="academy-hub"><section class="academy-welcome"><div class="container academy-welcome__grid"><div><span class="eyebrow">SPS Academy · Boys &amp; girls · TK–8th grade</span><h1 class="display">Soccer.<br><span>Let’s play.</span></h1><p class="lede">Training every Thursday.</p><p>Friendly coaching for beginners and advanced players. Develop dribbling, passing, ball control, and game understanding while having fun and building confidence.</p><p>Learn to compete with teamwork, effort, and sportsmanship. Families from every school are welcome.</p><p>Exact times, location, pricing, and registration details are coming soon.</p><a class="btn" href="/contact.html?role=Parent">Ask about soccer</a><p><a href="/sps-academy.html">All Academy programs</a></p></div><figure class="academy-collage__main">{img("giving-spsf", "Children playing soccer with their coach", eager=True)}</figure></div></section></main>'''
    write("academy/soccer/index.html", head("Soccer | SPS Academy", "Thursday soccer training for boys and girls in TK–8th grade. Beginners and advanced players welcome.", page) + header(page) + body + footer())

def sps_academy():
    page = "sps-academy.html"
    upcoming = "".join(f'''<article class="home-academy__card" style="display:flex;flex-direction:column;min-height:280px"><h3 class="display h-sm">{sport}</h3><div class="home-academy__copy" style="flex:1;justify-content:center;gap:20px"><span class="eyebrow">SPS Academy</span><p style="font-size:1.3rem;font-weight:700;color:#971719">Coming Soon</p><button class="btn" type="button" disabled style="opacity:.5;cursor:default;width:100%">Coming Soon</button></div></article>''' for sport in ["Soccer Training"])

    body = f'''<style>@media(max-width:960px){{.academy-welcome__grid .academy-hero-logo{{position:absolute;top:20px;right:0;max-width:100px!important}}.academy-welcome__grid:has(.academy-hero-logo){{position:relative;gap:24px}}}}</style><main id="main" class="academy-hub">
<section class="academy-welcome">{FIELD_SVG}<div class="container academy-welcome__grid"><div><span class="eyebrow">SPS Academy · Boys &amp; girls · TK–8th grade</span><h1 class="display"><span>SPS Academy</span><br>Your next level<br>skill development</h1><p class="lede">Build skills. Find confidence. Enjoy the game.</p><p>Our friendly, supportive training helps beginners and advanced players strengthen their fundamentals while enjoying the game. Through purposeful practice and plenty of play, athletes build confidence, challenge themselves, and learn how to compete.</p><p>Open to boys and girls in TK–8th grade from every school. Our professional coaches meet players where they are, help them improve step by step, and encourage effort, teamwork, and sportsmanship.</p><a class="btn" href="#academy-programs">Find your program</a></div><div class="academy-hero-logo" style="width:100%;max-width:540px;justify-self:center;align-self:center;mix-blend-mode:multiply">{img("sps-academy-shield", "SPS Academy shield logo with sports and strength training icons", eager=True, extra=' style="width:100%;height:auto;object-fit:contain"')}</div></div></section>
<section class="section home-academy academy-choices" id="academy-programs"><div class="container">
<div style="display:flex;flex-direction:column;align-items:flex-start;gap:24px;margin-bottom:32px"><div><span class="eyebrow">Find training near you</span><h2 id="academy-area-title" style="font-size:clamp(1.6rem,3vw,2.4rem);font-weight:800;margin-top:12px">Peninsula · California</h2></div><div style="display:grid;gap:8px;min-width:min(100%,300px)"><label for="academy-area" style="font-weight:800">Choose your area</label><select id="academy-area" style="width:100%;padding:14px 42px 14px 16px;border:2px solid #971719;border-radius:12px;background:#fffdf8;color:#211616;font:inherit;font-weight:700"><option value="peninsula">Peninsula</option><option value="sf">San Francisco · Coming Soon</option><option value="sj">San Jose · Coming Soon</option></select></div></div>
<div id="peninsula-programs" class="home-academy__grid academy-weekly-grid">
<article class="home-academy__card"><h3 class="display h-sm">Basketball Training</h3>{img("basket7357", "SPS Academy basketball players and coaches")}<div class="home-academy__copy"><span class="eyebrow" style="color:#000">Starting January 2027:</span><div class="btn-row"><a class="btn" href="/academy/basketball/monday/">Monday · 5:00–6:00 PM</a><a class="btn" href="/academy/basketball/sunday/">Sunday · 3:00–4:30 PM</a></div></div></article>
<article class="home-academy__card"><h3 class="display h-sm">Athletic Development</h3>{img("performanceclub-hero", "Coach demonstrating an athletic training exercise to young athletes")}<div class="home-academy__copy"><span class="eyebrow" style="color:#000">Starting January 2027:</span><a class="btn" style="margin-top:0" href="/academy/athletic-performance/">Saturday · 3:00–4:30 PM</a></div></article>
{upcoming}
</div><div id="area-coming-soon" hidden style="padding:48px 28px;border:1px solid #eadbc7;border-radius:26px;background:#fffdf8;text-align:center" role="status"><p style="color:#971719;font-size:1.8rem;font-weight:800;margin-bottom:12px">Coming Soon</p><p>We’re preparing to bring SPS Academy training to this area. Contact us to share your interest.</p><a id="area-interest" class="btn" href="/contact.html?interest=San%20Francisco" style="margin-top:24px">Ask about this area</a></div>
<script>(()=>{{const select=document.getElementById('academy-area');select.addEventListener('change',()=>{{const names={{peninsula:'Peninsula · California',sf:'San Francisco · California',sj:'San Jose · California'}};document.getElementById('academy-area-title').textContent=names[select.value];document.getElementById('peninsula-programs').hidden=select.value!=='peninsula';document.getElementById('area-coming-soon').hidden=select.value==='peninsula';document.getElementById('area-interest').href='/contact.html?interest='+encodeURIComponent(select.value==='sf'?'San Francisco':'San Jose');}});const area=new URLSearchParams(location.search).get('area');if(['peninsula','sf','sj'].includes(area)){{select.value=area;select.dispatchEvent(new Event('change'));}}}})();</script><style>#peninsula-programs[hidden],#area-coming-soon[hidden]{{display:none}}</style>
</div></section>
<div class="pt-ribbon"><span>Boys &amp; girls · TK–8th grade</span><span>Beginners to advanced</span><span>Professional coaching</span></div>
<section class="section academy-values"><div class="container academy-values__grid"><article>{icon("basketball")}<h2>Learn the essentials</h2><p>Develop strong fundamentals through clear instruction, purposeful repetition, and fun activities that keep players engaged.</p></article><article>{icon("users")}<h2>Find your people</h2><p>Meet other young athletes, make friends, and enjoy getting better together.</p></article><article>{icon("heart")}<h2>Grow beyond the game</h2><p>Build confidence and learn to compete with effort, resilience, teamwork, and respect for others.</p></article></div></section>


<section class="section pt-finish"><div class="container"><span class="eyebrow">Your next step starts here</span><h2 class="display h-lg">Not sure where<br>to <span>start?</span></h2><p>Tell us your athlete’s age, experience, and goals. We’ll help you find the right program.</p><a class="btn btn--cream" href="contact.html?role=Parent">Ask about a program</a></div></section>
</main>'''
    write(page, head("SPS Academy | Programs Open to Everyone", "Basketball and athletic development for TK–8th grade, from beginners to advanced players. Professional coaching open to every school.", page) + header(page) + body + footer())

def private_group_training():
    page = "private-group-training.html"
    sport_cards = "".join(f'<article>{icon(key)}<h3>{"Running club" if key == "run" else name}</h3><p>{description}</p></article>' for key,name,description in SPORTS if key != "football")
    body = f'''<main id="main" class="private-training">
<section class="pt-hero">{FIELD_SVG}<div class="container pt-split"><div class="pt-hero-copy"><span class="eyebrow">Your friends. Your sport. Your next level.</span><h1 class="display">Private<br><span>training.</span></h1><p class="lede">Your goals. Our coaching.</p><p>Professional sports coaching for individuals and groups. Train one-on-one or bring 6–20 friends, classmates, or teammates to get ready for a school season, sharpen your skills, or simply have fun together.</p><p class="pt-hero-proof">Already coaching families privately across many different schools.</p><a class="btn" href="#training-inquiry">Request private training</a></div><div class="pt-collage"><figure class="pt-collage-main">{img("performanceclub-hero", "An SPS coach guiding young athletes through an exercise in the gym", eager=True)}</figure><figure class="pt-collage-inset">{img("giving-joy", "Coach and young athletes having fun together in a gym", sizes="260px", eager=True)}<figcaption>Better together.</figcaption></figure><div class="pt-group-seal"><strong>6–20</strong><span>kids in your crew</span></div></div></div></section>
<div class="pt-ribbon"><span>Professional coaches</span><span>Your group. Your goals.</span><span>We handle the details</span></div>
<section class="section" id="training-inquiry"><div class="container pt-split"><figure>{img("giving-banner", "SPS athletes and coaches gathered on an outdoor sports court")}</figure><div class="pt-inquiry-card"><span class="eyebrow">Let’s build your training plan</span><h2 class="display h-lg">Tell us about<br><span class="outline">your group.</span></h2><p>Share your sport, the number and ages of participants, your goals, and your preferred schedule and location. Our team will follow up with availability, session options, and pricing. We’ll coordinate the professional coach, location, family enrollment, and payments.</p><p class="pt-note">Training details are confirmed with our team before booking.</p><form class="pt-inquiry" action="contact.html#form-title" method="get"><input type="hidden" name="role" value="Parent"><div class="field"><label for="pt-sport">What sport is your family looking for?</label><select id="pt-sport" name="training_sport" required><option value="">Choose a sport</option><option>Basketball</option><option>Soccer</option><option>Volleyball</option><option>Tennis</option><option>Running club</option><option>Cheerleading</option></select></div><div class="field"><label for="pt-size">How many kids are in your group? <span class="opt">(optional)</span></label><input id="pt-size" type="number" name="training_size" min="1" max="100" placeholder="Typically 6–20 kids"></div><button class="btn" type="submit">Continue your inquiry</button><p class="pt-note">Next, share your contact details and preferred schedule. This is an inquiry, not a booking.</p></form>
<p class="pt-note">Or email <a href="mailto:{EMAIL}?subject=Private%20group%20training">{EMAIL}</a></p></div></div></section>
<section class="section pt-story"><div class="container pt-split"><div><span class="eyebrow">More personal. More purposeful.</span><h2 class="display h-lg">Great coaching.<br><span class="outline">Your way.</span></h2></div><div class="pt-benefits"><article><h3>Coaching with a purpose</h3><p>Experienced coaches help athletes build fundamentals, improve technique, and develop confidence through clear instruction and encouragement.</p></article><article><h3>What is small-group training?</h3><p>Small groups typically bring together 6–20 friends or classmates who want to get ready for a school sports season, develop their skills, or simply have fun together. Professional coaching is shaped around the group’s ages, experience, and goals.</p></article><article><h3>We handle the arrangements</h3><p>We provide professional coaches and take care of family enrollment, payments, and the training location. Share your group’s sport, ages, and availability, and we’ll help organize the details.</p></article></div></div></section>
<section class="section pt-sports"><div class="container"><span class="eyebrow">Find your sport</span><h2 class="display h-lg">One group.<br><span class="outline">So many possibilities.</span></h2><p class="lede">Choose a sport to focus on or ask about a multi-sport experience.</p><div class="pt-sport-grid">{sport_cards}</div><p class="pt-note">Have another sport in mind? Ask us about coaching availability for your group.</p></div></section>

<section class="section pt-finish"><div class="container"><span class="eyebrow">We do more than coach. We build character.</span><h2 class="display h-lg">Make your next<br>move <span>together.</span></h2><p>Choose your sport. Gather your group. We’ll bring the coaching and coordinate enrollment, payments, and location.</p><a class="btn btn--cream" href="#training-inquiry">Build your group’s plan</a></div></section>
</main>'''
    write(page, head("Private Training | Stanford Park Sports", "Professional private group sports training for friends and teammates in California. Explore sports and request a training plan for your group.", page) + header(page) + body + footer())

# ================================================= FAMILY GIVING CAMPAIGN
def help_more_kids_play():
    body = f'''<main id="main" class="giving-page">
<section class="giving-hero" aria-labelledby="giving-title">
  <div class="container giving-hero__grid">
    <div class="giving-hero__copy"><span class="eyebrow">Stanford Park Sports Foundation</span><h1 class="display" id="giving-title">Help us be there<br><span>for more kids.</span></h1><p>Help bring exceptional sports coaching and mentorship to children whose families couldn’t otherwise afford it. Together, we can give more children the confidence, connection, and opportunity to grow.</p><a class="btn" href="#payment">Donate now {icon("heart")}</a><span class="giving-trust">{icon("shield")} A registered 501(c)(3) nonprofit · EIN {EIN}</span></div>
    <div class="giving-hero__visual"><figure class="giving-hero__photo">{img("flagcard", "Young Stanford Park Sports players standing together with their coaches on a school field", eager=True)}</figure><div class="giving-hero__inset">{img("giving-together", "Young athletes and coaches smiling together outdoors", sizes="240px")}</div><span class="giving-hero__seal">{icon("heart")}<span>One community.<br>More kids playing.</span></span></div>
  </div>

<a class="giving-scroll-cue" href="#payment"><span>Make a difference below</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3v17M5 13l7 7 7-7"/></svg></a>
</section>
<div class="giving-ribbon giving-ribbon--moving" role="region" aria-label="More confidence. More connection. More chances to play. Every child belongs. Stronger together. Big dreams start here. Give the gift of play."><div class="giving-ribbon__track" aria-hidden="true"><div class="giving-ribbon__group"><span>More confidence.</span><span>More connection.</span><span>More chances to play.</span><span>Every child belongs.</span><span>Stronger together.</span><span>Big dreams start here.</span><span>Give the gift of play.</span></div><div class="giving-ribbon__group"><span>More confidence.</span><span>More connection.</span><span>More chances to play.</span><span>Every child belongs.</span><span>Stronger together.</span><span>Big dreams start here.</span><span>Give the gift of play.</span></div></div><button class="giving-ribbon__pause" type="button" aria-label="Pause moving messages" aria-pressed="false" onclick="const paused=this.parentElement.classList.toggle('is-paused');this.setAttribute('aria-pressed',String(paused));this.setAttribute('aria-label',paused?'Play moving messages':'Pause moving messages');this.textContent=paused?'Play':'Pause'">Pause</button></div>

<section class="giving-photo-strip" aria-label="More moments from our sports community"><div class="container giving-photo-strip__grid">
{img("giving-community-extra", "Children and coaches enjoying time together on the field", sizes="(max-width: 600px) 45vw, 20vw")}
{img("giving-court", "Young athletes and coaches together on an outdoor school court", sizes="(max-width: 600px) 45vw, 20vw")}
{img("giving-jaxon", "Young athletes visiting a basketball arena together", sizes="(max-width: 600px) 45vw, 20vw")}
{img("giving-team", "Foundation soccer players together on a school field", sizes="(max-width: 600px) 45vw, 20vw")}
{img("giving-bus", "Young athletes gathered beside the Stanford Park Sports bus", sizes="(max-width: 600px) 45vw, 20vw")}
</div></section>
<section class="section giving-form-section" id="give" aria-labelledby="giving-form-title"><div class="container giving-form-grid"><div class="giving-form-copy"><span class="eyebrow">Give a child a chance to play</span><h2 class="display h-lg" id="giving-form-title">Small act.<br><span class="outline">Lasting impact.</span></h2><p class="lede">Help a child find their team. Choose a one-time gift or make a difference every month.</p><p>We’ve already supported hundreds of children. Your gift helps bring professional coaching, quality training, and mentorship to more schools serving low-income families.</p><div class="giving-form-benefits"><span>{icon("check")} Scholarships for families</span><span>{icon("check")} Caring coaches and equipment</span><span>{icon("check")} Free sports in more schools</span></div><span class="giving-trust">{icon("shield")} Secure giving through Donorbox</span></div><div class="giving-form-panel" id="payment"><script src="https://donorbox.org/widget.js" async></script><iframe src="https://donorbox.org/embed/stanford-park-sports-foundation" name="donorbox" title="Donate to Stanford Park Sports Foundation" allow="payment" allowpaymentrequest height="900" width="100%" style="border:0;max-width:500px;min-width:250px;max-height:none" loading="eager"></iframe><p class="giving-form-fallback">Having trouble with the form? <a href="{DONORBOX_URL}" target="_blank" rel="noopener noreferrer">Open our donation page<span class="sr-only"> in a new tab</span></a>.</p></div><aside class="giving-other-compact" aria-labelledby="giving-other-title"><h3 id="giving-other-title">Other ways to give</h3><div><h4>{icon("mail")} Mail a check</h4><p>Payable to <strong>Stanford Park Sports Foundation INC</strong><br>825 Live Oak Ave, Unit E<br>Menlo Park, CA 94025</p></div><div><h4>{icon("shield")} Bank transfer</h4><p><a href="mailto:{EMAIL}?subject=Bank%20transfer%20donation">Email us for transfer instructions</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></aside></div></section>

<section class="section giving-letter" aria-labelledby="giving-families">
  <div class="container giving-letter__grid"><div><span class="eyebrow">To our SPS families</span><h2 id="giving-families" class="display h-lg">You know<br><span class="outline">that feeling.</span></h2><figure class="giving-letter__photo">{img("giving-mentorship", "SPS Academy coaches mentoring young basketball players in a gym", sizes="(max-width: 960px) 100vw, 40vw")}</figure></div><div class="giving-prose"><p class="lede">The excitement before practice. The pride after learning something new. The friendships that last beyond the final whistle.</p><p>Whether your family joined us through a school program or SPS Academy, you’re part of the Stanford Park Sports community. You’ve seen how much a caring coach and a chance to play can mean to a child.</p><p>For some families, program fees put that experience out of reach. We want more children to have the same opportunity to move, grow, and belong—regardless of what their family can afford.</p><p>Families have shared how much they appreciate what our coaches do for their children. That encouragement drives our work. If SPS has made a difference for your child, please help us share that experience with another family.</p><p class="giving-signoff">Thank you for being part of our community.<br><strong>The Stanford Park Sports team</strong></p></div></div>
</section>
<section class="section giving-impact" aria-labelledby="giving-impact-title"><div class="container"><div class="section-head"><span class="eyebrow">What your generosity supports</span><h2 id="giving-impact-title" class="display h-lg">A chance to play.<br><span class="outline">So much more to gain.</span></h2><p class="lede">High-level coaching. Lasting confidence. Stronger character.</p><p>Here are three ways your support helps bring professional coaching and mentorship to more children.</p></div><div class="giving-impact__grid">
<article>{img("giving-spsf", "Children enjoying soccer with a Stanford Park Sports Foundation coach")}<div class="giving-impact__copy">{icon("heart")}<h3>Help buy sports equipment</h3><p class="giving-impact__amount">$200</p><p>Helps us buy balls, cones, and training gear so more children can take part in active, high-quality sports programs.</p></div></article>
<article>{img("giving-academy", "SPS Academy basketball players and coaches together beside the Stanford Park Sports bus")}<div class="giving-impact__copy">{icon("users")}<h3>Open the door to academy</h3><p class="giving-impact__amount">$2,000</p><p>Can help cover an athlete’s academy season, with high-level coaching, focused skill development, and mentorship that helps young athletes grow.</p></div></article>
<article>{img("giving-cheer-team", "Young athletes and their coach in Foundation shirts in a gym")}<div class="giving-impact__copy">{icon("school")}<h3>Launch a new school program</h3><p class="giving-impact__amount">$5,000+</p><p>Helps us start a brand-new multi-sport program at a new school serving low-income families, bringing quality coaching, mentorship, and more chances to play.</p></div></article>
</div><div class="giving-equipment"><div>{icon("heart")}<strong>Even $50 makes a difference.</strong></div><p>A $50 gift helps us buy sports equipment—the balls, cones, and training gear that get kids moving.</p><a class="btn" href="#payment">Give the gift of play</a></div></div></section>
<section class="section giving-community" aria-labelledby="giving-community-title"><div class="container giving-community__grid"><div class="giving-community__photos">{img("giving-banner", "Young athletes and coaches gathered behind a Stanford Park Youth Sports banner on an outdoor court")}</div><div><span class="eyebrow">One community. More possibility.</span><h2 id="giving-community-title" class="display h-lg">Every child<br>deserves <span class="outline">a chance.</span></h2><p class="lede">To be part of a team. To try something new. To have someone cheering them on.</p><p>Stanford Park Sports brings experienced, high-level coaches across a wide range of sports into schools and communities. Through quality instruction, hard work, and mentorship, we help young athletes build skills, confidence, and character. Your support helps bring that same standard of coaching to more children, regardless of their family’s income.</p></div></div></section>
<section class="section giving-moments" aria-labelledby="giving-moments-title"><div class="container"><div class="section-head"><span class="eyebrow">The people behind the play</span><h2 class="display h-lg" id="giving-moments-title">Real people.<br><span class="outline">A shared purpose.</span></h2></div><div class="giving-moments__grid">
<figure>{img("giving-joy", "A coach and young athletes enjoying a joyful moment in the gym")}<figcaption>Learning, playing, and growing together.</figcaption></figure>
<figure>{img("performanceclub-hero", "Coach guiding young athletes through a training exercise")}<figcaption>Confidence that grows with every practice.</figcaption></figure>
<figure>{img("giving-coaching-team", "Five Stanford Park Sports coaches together on a school court")}<figcaption>Caring coaches. A shared purpose.</figcaption></figure>
</div></div></section>
<section class="section giving-cta" aria-labelledby="giving-cta-title"><div class="container"><span class="eyebrow">Let’s bring more kids into the game</span><h2 id="giving-cta-title" class="display h-lg">Your family is<br>part of <span>what’s next.</span></h2><p>Make a one-time gift or become a monthly supporter using the donation form above. Every act of generosity helps us work toward a community where more children can play.</p><a class="btn btn--cream" href="#payment">Donate to help kids play {icon("heart")}</a><p class="giving-cta__trust">Stanford Park Sports Foundation · Registered 501(c)(3)<br>EIN {EIN} · Donations are tax-deductible.</p><a class="giving-question" href="mailto:{EMAIL}?subject=Supporting%20more%20kids">Questions about giving? Get in touch {icon("arrow")}</a></div></section>
</main>'''
    write("help-more-kids-play.html", head("Help More Kids Play | Stanford Park Sports Foundation", "Help bring sports to more children from low-income families. Support scholarships, coaching, equipment, and free programs through Stanford Park Sports Foundation.", "help-more-kids-play.html") + header("help-more-kids-play.html") + body + footer())

# ---------------------------------------------------------------- launch files
def launch_files():
    pages = ["", "about.html", "programs.html", "schools.html", "get-involved.html", "donate.html", "contact.html", "academy/athletic-performance", "help-more-kids-play", "private-group-training", "sps-academy", "academy/basketball", "academy/soccer", "academy/basketball/monday/", "academy/basketball/sunday/"]
    redirects = f"""# Old Wix addresses (.org Foundation site + .com site) -> new pages (301 keeps Google rankings)
/academy/athletic-performance /academy/athletic-performance/index.html 200
/help-more-kids-play /help-more-kids-play.html 200
/private-group-training /private-group-training.html 200
/sps-academy /sps-academy.html 200
/academy/basketball /academy/basketball/index.html 200
/academy/soccer /academy/soccer/index.html 200
/about-us            /about.html          301
/coach               /get-involved.html#coach       301
/copy-of-coach       /get-involved.html#volunteer   301
/copy-of-coach-1     /get-involved.html#supporter   301
/copy-of-supporter   /schools.html        301
/contact-8           /contact.html        301
/schools             /schools.html        301
/contact             /contact.html        301
/current-programs    /programs.html       301
/donate              /donate.html         301
/donate-spsf         /donate.html         301
/get-involved        /get-involved.html   301
# Old Wix registration links -> contact page until online registration launches
/reg-*               /contact.html?role=Parent   302
"""
    robots = f"""User-agent: *
Disallow: /tools/
Disallow: /flyer/
Disallow: /options.html
Disallow: /hero-options.html
Sitemap: {SITE_URL}/sitemap.xml
"""
    urls = "".join(f"  <url><loc>{SITE_URL}/{p}</loc></url>\n" for p in pages)
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    for name, body in [("_redirects", redirects), ("robots.txt", robots), ("sitemap.xml", sitemap)]:
        with open(os.path.join(SITE, name), "w") as f:
            f.write(body)
        print("wrote", name)


if __name__ == "__main__":
    favicon()
    home(); about(); programs(); schools(); donate(); get_involved(); contact(); athletic_performance(); help_more_kids_play(); private_group_training(); sps_academy(); academy_basketball(); academy_soccer(); basketball_sessions()
    launch_files()
