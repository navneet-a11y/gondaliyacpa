#!/usr/bin/env python3
"""Build post.html for the Ontario business start-up cost post from source.md + corrections.json."""
import html, json, re

HERE = __file__.rsplit("/", 1)[0] or "."
src = open(f"{HERE}/source.md", encoding="utf-8").read()
for c in json.load(open(f"{HERE}/corrections.json", encoding="utf-8")):
    src = src.replace(c["from"], c["to"])
lines = src.splitlines()[1:]

H1 = "How Much Does It Cost to Start a Business in Ontario? Registration, Licences, Insurance and Accounting"
H2SEO = "Cost to Start a Business in Ontario: Ontario Business Registration Cost, Licences, Insurance, and Small Business Startup Costs Explained"
ISO = "2026-11-30"
SLUG = "cost-to-start-business-ontario"
OC = "https://opencorporationfor35.ca/"
UP = OC + "wp-content/uploads/2026/11/"
DIR = "ontario-business-startup-cost"
FEATURED = "Cost-to-Start-Business-Ontario-Featured.jpg"
DESC = "How much it costs to start a business in Ontario in 2026: $60 business name, $300 incorporation, free annual return, licences, WSIB, CPP and EI, insurance and accounting."

SECTIONS = {
    "Overview of Business Registration Costs in Ontario": (1, "toc-overview", "Registration Costs", "blue", "The Basics"),
    "Ontario Business Registry: Online, Mail, and Email Registration Methods": (2, "toc-registry", "Registering and Name Searches", "teal", "Registry"),
    "Incorporation in Ontario: What It Means and Why It Matters": (3, "toc-incorporation", "Incorporation Costs", "gold", "Incorporation"),
    "Essential Licences and Permits Required for Ontario Businesses": (4, "toc-licences", "Licences, WSIB and Payroll", "green", "Licences"),
    "Small Business Insurance Costs in Ontario: Types and Pricing Overview": (5, "toc-insurance", "Insurance, Accounting and Filings", "red", "Running Costs"),
    "Applicable Legislation Governing Business Registration and Operations in Ontario": (6, "toc-legislation", "Laws, Contacts and Next Steps", "blue", "Rules"),
    "FAQs About Starting a Business in Ontario": (7, "toc-faq", "Frequently Asked Questions", "teal", "FAQ"),
    "Sole Proprietorship vs Ontario Corporation: Cost Comparison": (8, "toc-comparison", "Cost Comparison and Our Service", "gold", "Summary"),
}
H3 = """Understanding Business Structures and Associated Registration Fees
Registering a Sole Proprietorship in Ontario: Costs and Process
Corporation Registration in Ontario: Fees and Requirements
Not-for-Profit and Co-operative Corporation Registration Costs
Extra-Provincial Corporation Registration Costs and Considerations
Accepted Payment Methods for Business Registration Fees
Service Standards and Processing Times for Various Business Registrations
Corporate Search Services: Fees and Processing Times
Distinction Between Ontario Business Identification Number (BIN) and CRA Business Number (BN)
Reasons to Incorporate: Limited Liability, Tax Advantages, Capital Raising, and Planning
Detailed Breakdown of Incorporation Costs in Ontario and Canada
Provincial versus Federal Incorporation Costs: Comparison and Implications
Additional One-Time and Ongoing Incorporation Expenses to Anticipate
Home-Based Business Licence Costs and Eligibility in Ontario
Municipal Licensing Costs Including Toronto Specific Requirements
WSIB Registration and Premium Rates for Small Businesses in Ontario
Employer Cost Obligations: CPP, EI, and Ontario Employer Health Tax (EHT) Exemptions
Accounting Fees and Requirements for Small Businesses in Ontario
Payroll Setup and Ongoing Compliance Costs
Annual Filings and Regulatory Fees for Ontario Businesses
Optional and Up-Sell Services Related to Business Registration and Maintenance
Important Legal and Regulatory References With Embedded Official Links
Contact Information for Ontario Business Registration Support and Enquiries
Next Steps and Resources for New Ontario Business Owners
Transparency Statements, Disclaimers, and Pricing Fluctuation Notices
Cost to Start Your Business With Our Service
DIY vs Online Service vs CPA: Tradeoffs
How We Help You Budget and Set Up Your Business
What Deliverables Do You Get?
Risks, Compliance Issues and Prevention Controls
Preparation Checklist Before Starting
Industry Start-Up Costs Comparison
A Realistic Numeric Walkthrough
Choosing a CPA to Help You Start Your Business
Why Trust Open Corporation for $35 (a department of Gondaliya CPA)""".splitlines()
H4 = """Business Identification Number (BIN)
Canada Revenue Agency (CRA) Business Number (BN)""".splitlines()
H5 = []
LEVEL = {**{h: 2 for h in SECTIONS}, **{h: 3 for h in H3}, **{h: 4 for h in H4}}
LISTY = {"Sole Proprietorship vs Ontario Corporation: Cost Comparison", "Next Steps and Resources for New Ontario Business Owners",
         "Cost to Start Your Business With Our Service", "DIY vs Online Service vs CPA: Tradeoffs", "How We Help You Budget and Set Up Your Business",
         "What Deliverables Do You Get?", "Risks, Compliance Issues and Prevention Controls", "Preparation Checklist Before Starting",
         "Industry Start-Up Costs Comparison", "A Realistic Numeric Walkthrough", "Choosing a CPA to Help You Start Your Business"}
TAILS = ("If you want expert help",)
FAQ_H = "FAQs About Starting a Business in Ontario"

LINKS = {
    "_intro": ("CRA business number registration", OC + "business-number-cra-account-registration/"),
    "Overview of Business Registration Costs in Ontario": ("sole proprietorship or corporation", OC + "guides/how-to-incorporate-in-canada/"),
    "Understanding Business Structures and Associated Registration Fees": ("A corporation costs more at the start", OC + "convert-sole-proprietorship-corporation/"),
    "Registering a Sole Proprietorship in Ontario: Costs and Process": ("register your business name at ServiceOntario", OC + "sole-proprietorship-registration/"),
    "Corporation Registration in Ontario: Fees and Requirements": ("Choose a company name that follows rules", OC + "named-company-incorporation-nuans/"),
    "Extra-Provincial Corporation Registration Costs and Considerations": ("extra-provincial registration fees", OC + "extra-provincial-registration/"),
    "Ontario Business Registry: Online, Mail, and Email Registration Methods": ("third-party services like Open Corporation", OC + "incorporation-service-35/"),
    "Service Standards and Processing Times for Various Business Registrations": ("Double-check all info before submitting", OC + "guides/incorporation-documents-checklist/"),
    "Corporate Search Services: Fees and Processing Times": ("A NUANS report gives you", OC + "nuans-report-20/"),
    "Distinction Between Ontario Business Identification Number (BIN) and CRA Business Number (BN)": ("It’s easy to mix up BIN and BN", OC + "guides/business-number-cra-accounts/"),
    "Incorporation in Ontario: What It Means and Why It Matters": ("file articles of incorporation", OC + "guides/articles-of-incorporation-explained/"),
    "Reasons to Incorporate: Limited Liability, Tax Advantages, Capital Raising, and Planning": ("Tax Advantages", OC + "guides/small-business-deduction/"),
    "Detailed Breakdown of Incorporation Costs in Ontario and Canada": ("If you use services like Open Corporation for $35", OC + "pricing/"),
    "Provincial versus Federal Incorporation Costs: Comparison and Implications": ("Federal incorporation costs less upfront", OC + "incorporate-federally-in-canada/"),
    "Additional One-Time and Ongoing Incorporation Expenses to Anticipate": ("Minute Book Preparation", OC + "minute-book-preparation/"),
    "Essential Licences and Permits Required for Ontario Businesses": ("Skipping needed licences", OC + "guides/what-happens-after-you-incorporate/"),
    "Home-Based Business Licence Costs and Eligibility in Ontario": ("If you work from home", OC + "guides/registered-office-address/"),
    "WSIB Registration and Premium Rates for Small Businesses in Ontario": ("count WSIB premiums", OC + "payroll-service/"),
    "Employer Cost Obligations: CPP, EI, and Ontario Employer Health Tax (EHT) Exemptions": ("Canada Pension Plan (CPP)", OC + "guides/payroll-setup-new-corporation/"),
    "Accounting Fees and Requirements for Small Businesses in Ontario": ("filing T2 returns", OC + "corporate-tax-filing-from-300/"),
    "Annual Filings and Regulatory Fees for Ontario Businesses": ("keep your business legal in Ontario", OC + "annual-return-filing/"),
    "Optional and Up-Sell Services Related to Business Registration and Maintenance": ("registered office addresses", OC + "address-service-100/"),
    "Applicable Legislation Governing Business Registration and Operations in Ontario": ("Ontario Business Corporations Act (OBCA)", OC + "how-to-incorporate-in-ontario/"),
    "Next Steps and Resources for New Ontario Business Owners": ("File registrations online", OC + "incorporation-form/"),
    "Transparency Statements, Disclaimers, and Pricing Fluctuation Notices": ("ask qualified CPAs", "https://gondaliyacpa.ca/consultation/"),
    "Sole Proprietorship vs Ontario Corporation: Cost Comparison": ("Corporations have higher accounting and compliance costs", OC + "incorporation-bookkeeping-bundle/"),
    "Cost to Start Your Business With Our Service": ("flat $35 fee", OC + "guides/cost-to-incorporate-in-canada/"),
    "How We Help You Budget and Set Up Your Business": ("WSIB enrolment", OC + "corporate-compliance-subscription/"),
    "What Deliverables Do You Get?": ("Access to CPA advice", OC + "services/"),
    "Choosing a CPA to Help You Start Your Business": ("T2 returns", OC + "guides/first-t2-return/"),
}

def callout(kind, tag, text):
    lead = f"<strong>{tag}:</strong> " if tag == "Risk Warning" else ""
    return f'<div class="gcpa-callout {kind}">\n<span class="co-tag">{tag}</span>\n<p>{lead}{text}</p>\n</div>'


def figure(name, alt, caption):
    return (f'<figure style="margin:22px 0;"><img src="{UP}{name}" alt="{html.escape(alt)}" style="width:100%;border-radius:12px;border:1px solid #d8e0e8;" />'
            f'<figcaption style="font-size:13px;color:#5a6b7b;text-align:center;padding:6px;">{html.escape(caption)}</figcaption></figure>')


import sys
sys.path.insert(0, f"{HERE}/../../assets")
from config import POSTS  # noqa: E402
CFG = next(p for p in POSTS if p["dir"] == DIR)
INFO = {i["after"]: figure(f'{CFG["short"]}-{i["name"]}.png', i["alt"], i["caption"]) for i in CFG["info"] if i["after"] != "__ALT__"}

CTA_MID = """<div class="gcpa-cta" style="background:linear-gradient(135deg,#0f2a4a 0%,#1c4a78 100%) !important;">
<h4>Budget your start-up with a CPA</h4>
<p>Incorporation from $35 including HST plus government fees, with a free CPA consultation on your structure, licences, WSIB and payroll accounts, and first-year costs. Please book a free consultation.</p>
<div class="gcpa-trust"><span>1300+ 5-star Google reviews</span><span>Xero Partner Award Winner 2026</span><span>CPA Ontario Firm 61330051</span><span>30-Day Money-Back Guarantee</span></div>
<div class="gcpa-btnrow"><a class="solid" href="https://gondaliyacpa.ca/consultation/">Book Free Consultation</a><a href="https://opencorporationfor35.ca/">Open Corporation For $35</a><a href="tel:+16472129559">647-212-9559</a></div>
</div>"""
BANNER = """<div class="gcpa-banner" style="background:linear-gradient(135deg,#0d3b66 0%,#0c7a7a 100%) !important;">
<div class="bt">Starting a business in Ontario? Please book a free consultation and we will list every fee, licence and account you need before you register.</div>
<div class="bb"><a class="solid" href="https://gondaliyacpa.ca/consultation/">Book Free Consultation</a><a href="mailto:info@gondaliyacpa.ca">info@gondaliyacpa.ca</a><a href="tel:+16472129559">647-212-9559</a></div>
</div>"""
BEFORE = {
    "Registering a Sole Proprietorship in Ontario: Costs and Process": callout("teal", "Key Stat", "<strong>$300:</strong> the Ontario Business Registry fee to incorporate online in 2026, against $60 to register a business name for five years and $200 to incorporate federally."),
    "Accepted Payment Methods for Business Registration Fees": callout("blue", "Worth Knowing", "Your Ontario corporation's annual return has no fee, but it is still due every year within six months after your year-end. Please put it in your calendar the day you incorporate."),
    "Provincial versus Federal Incorporation Costs: Comparison and Implications": callout("gold", "Our Actual Experience", "The surprise we see most often is not the filing fee but what follows it. A federal corporation that works in Ontario must also file an Ontario initial return, and owners who hire staff forget WSIB until a client asks for a clearance certificate. We list both with clients before they choose."),
    "WSIB Registration and Premium Rates for Small Businesses in Ontario": callout("red", "Risk Warning", "Please register with WSIB within 10 days of hiring your first worker if your industry is covered. Late registration can bring penalties and leaves you without coverage if a worker is hurt."),
    "Essential Licences and Permits Required for Ontario Businesses": CTA_MID,
    "Annual Filings and Regulatory Fees for Ontario Businesses": callout("red", "Risk Warning", "Please do not start work in food service, personal care or a regulated trade before your municipal licence and inspections are in place. Operating without a required licence can bring fines or a closure order."),
    "Contact Information for Ontario Business Registration Support and Enquiries": BANNER,
    "Next Steps and Resources for New Ontario Business Owners": callout("red", "Risk Warning", "Please keep business and personal money in separate accounts from day one. Mixing them raises your bookkeeping cost and, in a corporation, can turn withdrawals into taxable shareholder benefits."),
}
AFTER_FAQ = callout("teal", "Worth Knowing", "Government fees are only part of the budget. Please price insurance, a business bank account and bookkeeping before you register, since those usually cost more each year than the filings.")


def esc(s):
    return html.escape(s, quote=False)


def inline(s):
    parts, pos = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", s):
        parts.append(plain(s[pos:m.start()]))
        text, url = m.group(1), m.group(2)
        a = f'<a href="{esc(url)}">{esc(text)}</a>'
        parts.append(f"<sup>{a}</sup>" if text.isdigit() else a)
        pos = m.end()
    parts.append(plain(s[pos:]))
    return "".join(parts)


def plain(s):
    out = esc(s)
    out = re.sub(r"(https://\S+?)(?=\.?$)", r'<a href="\1">\1</a>', out)
    out = re.sub(r"(\[\d\])(?!:)", r"<sup>\1</sup>", out)
    out = re.sub(r"(?<=[a-z]\.)(\d)$", r"<sup>\1</sup>", out)
    out = re.sub(r"(?<=[a-z])([1-8])(?=[.)])", r"<sup>\1</sup>", out)
    return out


def labelled(s):
    m = re.match(r"^([^:]{2,60}?): (.+)$", s)
    if m and "http" not in m.group(1) and not s.startswith("[") and len(m.group(1).split()) <= 6:
        return f"<strong>{inline(m.group(1))}:</strong> {inline(m.group(2))}"
    return inline(s)


def table(rows):
    head = rows.pop(0)
    t = ['<figure class="wp-block-table">', "<table>", "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>", "<tbody>"]
    t += ["<tr>" + "".join(f"<td>{'<br>'.join(inline(p) for p in c.split(chr(10)))}</td>" for c in r + [""] * (len(head) - len(r))) + "</tr>" for r in rows]
    t += ["</tbody>", "</table>", "</figure>"]
    return "\n".join(t)


def numhead(h):
    n, i, label, colour, pill = SECTIONS[h]
    return (f"<h2>{esc(h)}</h2>\n<div class=\"gcpa-numhead\">\n<div class=\"num\" style=\"background:#0f2a4a !important;color:#ffffff !important;\">{n}</div>\n"
            f"<h4 id=\"{i}\" style=\"border:none;padding:0;margin:0;\">{esc(label)}</h4>\n<span class=\"gcpa-pill {colour}\">{esc(pill)}</span>\n</div>")


SMALL = '<p style="font-size:13.5px;color:#5a6b7b;margin:-6px 0 14px;">{}</p>'

# ---- parse the body ----
i = 0
while not lines[i].strip():
    i += 1
INTRO = lines[i].strip()
i += 1
cur, faq, notes = "_intro", [], []
sections, order = {"_intro": []}, ["_intro"]
while i < len(lines):
    ln = lines[i].rstrip()
    if not ln or ln == "---":
        i += 1
        continue
    if ln == FAQ_H:
        cur = ln
        order.append(cur)
        sections[cur] = []
        i += 1
        while lines[i].rstrip() not in LEVEL:
            q = lines[i].strip()
            if q.endswith("?"):
                j = i + 1
                while not lines[j].strip():
                    j += 1
                faq.append((q, lines[j].strip()))
                i = j
            i += 1
        continue
    if ln in LEVEL:
        cur = ln if ln not in sections else f"{ln}#{len(order)}"
        order.append(cur)
        sections[cur] = []
        if cur in INFO:
            sections[cur].append(INFO[cur])
        i += 1
        if ln in LISTY:
            while not lines[i].strip():
                i += 1
            items = []
            while i < len(lines) and lines[i].strip() and lines[i].rstrip() not in LEVEL:
                items.append(lines[i].rstrip())
                i += 1
            tail = items.pop() if items and items[-1].startswith(TAILS) else None
            sections[cur].append("<ul>\n" + "\n".join(f"<li>{labelled(x)}</li>" for x in items) + "\n</ul>")
            if tail:
                sections[cur].append(f"<p>{labelled(tail)}</p>")
        continue
    if ln.startswith("Alt text suggestion: "):
        alt_t = ln[len("Alt text suggestion: "):]
        i += 1
        while not lines[i].strip():
            i += 1
        cap = lines[i].strip()[len("Caption: "):]
        i += 1
        lic = next(x for x in CFG["info"] if x["after"] == "__ALT__")
        sections[cur].append(figure(f'{CFG["short"]}-{lic["name"]}.png', alt_t, cap))
        continue
    if ln == "[References]":
        sections[cur].append('<p style="font-size:14px;margin:18px 0 6px;"><strong>[References]</strong></p>')
        i += 1
        while not lines[i].strip():
            i += 1
        items = []
        while i < len(lines) and lines[i].strip():
            items.append(lines[i].strip())
            i += 1
        sections[cur].append('<ul style="font-size:14px;">\n' + "\n".join(f"<li>{inline(x)}</li>" for x in items) + "\n</ul>")
        continue
    if ln.startswith("https://"):
        items = []
        while i < len(lines) and lines[i].startswith("https://"):
            u = lines[i].strip()
            items.append(f'<li><a href="{esc(u)}">{esc(u)}</a></li>')
            i += 1
        sections[cur].append('<ul style="font-size:14px;">\n' + "\n".join(items) + "\n</ul>")
        continue
    if ln.startswith("Option\tDescription"):
        rows = [ln.split("\t")]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith("Verdict:"):
            x = lines[i].rstrip()
            if "\t" in x:
                rows.append(x.split("\t"))
            else:
                rows[-1][-1] += "\n" + x
            i += 1
        t = table([[c for c in r] for r in rows])
        sections[cur].append(t.replace("\n<br>", "<br>"))
        continue
    if ln.endswith("?") and ln not in LEVEL:
        sections[cur].append(f"<p><strong>{inline(ln)}</strong></p>")
        i += 1
        continue
    if ln == "--- References":
        ln = "References"
        lines[i] = ln
        continue
    if re.match(r"^\[[¹²³⁴⁵⁶⁷]", ln) or re.match(r"^\[\d\]: ", ln) or ln.startswith("*Data"):
        sections[cur].append(SMALL.format(inline(ln)))
        i += 1
        continue
    m = re.match(r"^\[\^(\d+)\]: (.+)$", ln)
    if m:
        notes.append((m.group(1), m.group(2)))
        i += 1
        if not any(re.match(r"^\[\^\d+\]: ", l) for l in lines[i:i + 3]):
            sections[cur].append(f'<p style="font-size:14px;margin:18px 0 6px;"><strong>Sources</strong></p>\n<ol start="{notes[0][0]}" style="font-size:14px;">\n'
                                 + "\n".join(f"<li>{esc(n)}</li>" for _, n in notes) + "\n</ol>")
            notes = []
        continue
    if re.match(r"^\d: ", ln):
        sections[cur].append(SMALL.format(inline(ln)))
        i += 1
        continue
    if "\t" in ln:
        rows = []
        while i < len(lines) and "\t" in lines[i]:
            rows.append(lines[i].rstrip().split("\t"))
            i += 1
        sections[cur].append(table(rows))
        continue
    if ln.endswith(":"):
        sections[cur].append(f"<p><strong>{inline(ln)}</strong></p>" if len(ln.split()) <= 6 else f"<p>{inline(ln)}</p>")
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and "\t" in lines[i]:
            continue
        block, ended_by = [], "blank"
        while i < len(lines):
            x = lines[i].rstrip()
            if not x:
                break
            if x in LEVEL:
                ended_by = "heading"
                break
            if x.endswith(":") or "\t" in x:
                ended_by = "lead"
                break
            block.append(x)
            i += 1
        closer = None
        if ended_by == "blank" and len(block) >= 3 and len(block[-1].split()) >= 12:
            closer = block.pop()
        if len(block) == 1 or (len(block) == 2 and len(ln.split()) <= 3):
            sections[cur].extend(f"<p>{labelled(x)}</p>" for x in block)
        elif block:
            sections[cur].append("<ul>\n" + "\n".join(f"<li>{labelled(x)}</li>" for x in block) + "\n</ul>")
        if closer:
            sections[cur].append(f"<p>{labelled(closer)}</p>")
        continue
    sections[cur].append(f"<p>{labelled(ln)}</p>")
    i += 1

# ---- links ----
SITE = r'<a [^>]*href="https://(opencorporationfor35\.ca/(?!wp-content)|gondaliyacpa\.ca/)'
INTRO_HTML = f"<p><strong>Open Corporation for $35 is a department of Gondaliya CPA.</strong> {esc(INTRO)}</p>"


def add_link(htmltext, phrase, url):
    for m in re.finditer(re.escape(esc(phrase)), htmltext):
        before = htmltext[:m.start()]
        if before.rfind("<") > before.rfind(">") or before.count("<a ") > before.count("</a>"):
            continue
        return htmltext[:m.start()] + f'<a href="{url}">{m.group(0)}</a>' + htmltext[m.end():]
    raise SystemExit(f"link phrase not found: {phrase}")


INTRO_HTML = add_link(INTRO_HTML, *LINKS["_intro"])
for h, (phrase, url) in LINKS.items():
    if h == "_intro":
        continue
    body = "\n".join(sections[h])
    assert not re.search(SITE, body), f"section already has a site link: {h}"
    sections[h] = [add_link(body, phrase, url)]

# ---- assemble ----
parts = []
for key in order[1:]:
    h = key.split("#")[0]
    if h in BEFORE:
        parts.append(BEFORE[h])
    if h in SECTIONS:
        parts.append(numhead(h))
    else:
        lvl = LEVEL[h]
        parts.append(f"<h{lvl}>{esc(h)}</h{lvl}>")
    if h == FAQ_H:
        parts.append('<div class="gcpa-faq" id="faq-main">')
        for q, a in faq:
            parts.append(f'<details><summary>{esc(q)}<span class="pl">+</span></summary>\n<div class="ans"><p>{esc(a)}</p></div></details>')
        parts.append("</div>")
        parts.append(AFTER_FAQ)
    parts.extend(sections[key])
BODY = "\n".join(parts)

HEAD = open(f"{HERE}/head.html", encoding="utf-8").read().replace("@@INTRO@@", INTRO_HTML)
A = HEAD + "\n" + BODY + "\n" + open(f"{HERE}/tail.html", encoding="utf-8").read()
tpl = open(f"{HERE}/template.html", encoding="utf-8").read()
B = open(f"{HERE}/widget.html", encoding="utf-8").read()
C = open(f"{HERE}/closing.html", encoding="utf-8").read()
page = re.sub(r'<div class="gcpa-hero"[\s\S]*?(?=<div id="ocf-chk">)', lambda m: A + "\n", tpl, count=1)
page = re.sub(r'<div class="s-head"[\s\S]*?(?=<button type="button" class="s-go")', lambda m: B, page, count=1)
page = re.sub(r'<div class="gcpa-cta"[^>]*>\s*<h4>Incorporate for \$35, HST included[\s\S]*$', lambda m: C, page, count=1)
assert "@@JSON@@" in page and "Ontario Start-Up Readiness Check" in page

ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "BlogPosting", "@id": f"{OC}{SLUG}/#article", "headline": H1,
     "description": DESC,
     "datePublished": ISO, "dateModified": ISO, "author": {"@type": "Person", "name": "Sharad Gondaliya, CPA"},
     "image": UP + FEATURED,
     "publisher": {"@type": "Organization", "name": "Open Corporation for $35", "description": "Open Corporation for $35 is a department of Gondaliya CPA.",
                   "parentOrganization": {"@type": "AccountingService", "name": "Gondaliya CPA Professional Corporation", "identifier": "CPA Ontario Firm Registration 61330051"}},
     "mainEntityOfPage": f"{OC}{SLUG}/"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
page = page.replace("@@JSON@@", '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + "\n</script>")
words = len(re.sub("<[^>]+>", " ", html.unescape(re.sub(r"<(style|script)[^>]*>.*?</\1>", "", page, flags=re.S))).split())
page = page.replace("@@READ@@", str(round(words / 220)))
open(f"{HERE}/post.html", "w", encoding="utf-8").write(page)
open(f"{HERE}/headings.txt", "w", encoding="utf-8").write("\n".join([H1, H2SEO] + [k.split("#")[0] for k in order[1:]]) + "\n")
print("words", words, "reading", round(words / 220), "faq", len(faq), "sections", len(order) - 1, "bytes", len(page))
