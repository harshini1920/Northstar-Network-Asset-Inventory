from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = Document()

# Page setup
section = doc.sections[0]
section.top_margin = Inches(0.55)
section.bottom_margin = Inches(0.55)
section.left_margin = Inches(0.7)
section.right_margin = Inches(0.7)

# Default font
style = doc.styles["Normal"]
style.font.name = "Arial"
style.font.size = Pt(9)
style.paragraph_format.space_after = Pt(3)

# Title
title = doc.add_heading("NORTHSTAR LEARNING", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph("NETWORK ASSET & ATTACK SURFACE EVIDENCE REPORT")
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.runs[0].bold = True
subtitle.runs[0].font.size = Pt(11)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("December Batch Practical Assessment | Evidence-based review").italic = True

doc.add_heading("1. Scope and Methodology", level=1)
doc.add_paragraph(
    "The assessment used the five approved hostnames: northstar.test, "
    "www.northstar.test, api.northstar.test, portal.northstar.test and "
    "docs.northstar.test. All domains and observations were treated as "
    "fictional training fixtures. Work was limited to the supplied offline "
    "certificate, archive, DNS, HTTP and URL-export evidence. No live "
    "resolution, requests, crawling, scanning or exploitation was performed."
)
doc.add_paragraph(
    "The subnet exercise allocated 10.44.20.0/24 using largest-first "
    "allocation: Training 10.44.20.0/26, Staff 10.44.20.64/27 and "
    "Services 10.44.20.96/28. The allocations do not overlap; "
    "10.44.20.112–10.44.20.255 remains unallocated."
)

doc.add_heading("2. Inventory Summary", level=1)

table = doc.add_table(rows=1, cols=2)
table.style = "Light Shading Accent 1"
table.rows[0].cells[0].text = "Inventory metric"
table.rows[0].cells[1].text = "Result"

data = [
    ("Passive unique candidates", "9"),
    ("Raw URL records", "14"),
    ("Approved raw URL records", "11"),
    ("Excluded URL records", "3"),
    ("Unique approved canonical URLs", "9"),
    ("Approved hosts", "5"),
    ("Distinct host + path routes", "8"),
]

for metric, value in data:
    cells = table.add_row().cells
    cells[0].text = metric
    cells[1].text = value

doc.add_heading("3. Important Observations", level=1)
doc.add_paragraph(
    "1. The www hostname is a CNAME of northstar.test, and its observed "
    "HTTP request returned a 301 redirect to the root URL (D02, H02)."
)
doc.add_paragraph(
    "2. docs.northstar.test is a CNAME of help.vendor.invalid. The supplied "
    "guides request returned HTTP 200, but the external provider remains "
    "outside the approved scope (D05, H05)."
)
doc.add_paragraph(
    "3. The portal root returned HTTP 403, while the API /health route "
    "returned HTTP 200. These observations apply only to the exact "
    "requested paths; they do not establish the response for portal /login "
    "or other API routes (H03, H04)."
)

doc.add_heading("4. Limitations", level=1)
doc.add_paragraph(
    "• Evidence represents a single supplied lab-session snapshot at T0. "
    "It does not establish current or permanent host and route availability."
)
doc.add_paragraph(
    "• The supplied evidence contains no direct HTTP observations for "
    "several inventoried routes. Route discovery, status codes and query "
    "parameters do not establish security vulnerabilities."
)

# Page 2
doc.add_page_break()

doc.add_heading("5. Attack Surface Review", level=1)
doc.add_paragraph(
    "Eight distinct host-plus-path routes were mapped across the five "
    "approved hosts. The inventory retains both search query values, "
    "groups them under the shared /search route, and labels the CSS file "
    "as a static asset. The portal login, API catalog and search routes "
    "were selected as priorities for future authorized review."
)

doc.add_heading("6. Recommended Follow-up Actions", level=1)
doc.add_paragraph(
    "The following actions are proposals only and require an authorized "
    "live lab session. They were not executed as part of this assessment."
)
doc.add_paragraph(
    "• DNS validation: query only api.northstar.test and record the DNS "
    "response type and returned address or alias."
)
doc.add_paragraph(
    "• HTTP validation: request only https://portal.northstar.test/login "
    "and record its HTTP status and response headers."
)
doc.add_paragraph(
    "• Review the /search and /v1/catalog routes only when explicit "
    "authorization and scope are provided. Respect the approved hostname "
    "list and any stated rate limits."
)
doc.add_paragraph(
    "• Do not test help.vendor.invalid or any other external or "
    "unapproved hostname without separate authorization."
)

doc.add_heading("7. Evidence Traceability", level=1)
doc.add_paragraph(
    "Subnet allocation: subnet_plan.csv and calculations.md. "
    "Passive discovery and scope: passive_inventory.csv (CT01–CT03, A01–A05). "
    "DNS and HTTP observations: active_evidence.csv (D01–D06, H01–H05). "
    "URL inventory: raw_urls.csv, urls_clean.csv and rejected_urls.csv "
    "(U01–U14). Attack surface: surface_map.csv and priorities.md."
)

doc.add_paragraph(
    "Conclusion: The supplied evidence supports a traceable offline "
    "inventory and a bounded review plan. It does not confirm any "
    "security vulnerability or authorize activity beyond the approved scope."
)

# Footer
for sec in doc.sections:
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Northstar Learning | Training Evidence Report")

doc.save("report.docx")
print("Report created successfully: report.docx")
