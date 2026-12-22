"""Batch 2 lesson images (uploaded 2026-12-22): proposed photo -> lesson mapping. Run to regenerate the preview."""
import html, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_roadmap as br
from placeholder_plan import CDN

PHOTOS = {  # media_id: (name, file)
 6776087: ("Golden Roadmap Financial Planning", "5160883-acc7-87-aab-221c07b88e1_Golden_Roadmap_Financial_Planning.png"),
 6776088: ("Understanding Debt and Credit Planning", "217532f-84dc-daf-f3fa-40dd58b4b624_Understanding_Debt_and_Credit_Planning.png"),
 6776058: ("Focused Study Session", "cc6a48c-3bb-83f0-bf37-40becfaa3262_Focused_Study_Session.png"),
 6776089: ("Focused Credit Report Review", "0e4073-ed5-f7af-834-d57118ae8_Focused_Credit_Report_Review.png"),
 6776052: ("Thoughtful Café Moment with Tablet", "d34b8c8-cb40-80c5-1cb5-500e44e04c15_Thoughtful_Caf_Moment_with_Tablet.png"),
 6776056: ("Diverse Professionals in Golden Light", "50a8c71-5d4e-641d-d65-d5f54b28eee_Diverse_Professionals_in_Golden_Light.png"),
 6776059: ("Thoughtful Entrepreneur at Work", "1d3e4f1-873-72b7-d673-2b570de85bbc_Thoughtful_Entrepreneur_at_Work.png"),
 6775982: ("Focused Designer in a Warm Studio", "26c0a3c-6dfd-7f-6673-8e630d4c13e_Focused_Designer_in_a_Warm_Studio.png"),
 6776085: ("Thoughtful Café Tablet Moment", "6cd4b55-5f0c-2204-b023-62c0f86e0ec8_Thoughtful_Caf_Tablet_Moment.png"),
 6776054: ("Collaborative Workshop Bookkeeping", "4c4060-3f3-2383-46f2-46d0b4acdbf_Collaborative_Workshop_Bookkeeping.png"),
 6776053: ("Contractor Reviewing an Invoice at Work", "f2c3337-74e-06e-e03c-85d0d18a12c_Contractor_Reviewing_an_Invoice_at_Work.png"),
 6776055: ("Focused Financial Analysis at a Warm Office Desk", "78ae4-0d2d-6f2c-c56a-bbff3c7adf_Focused_Financial_Analysis_at_a_Warm_Office_Desk.png"),
 6775988: ("Focused Construction Site Measurement", "f474446-ffb0-43dc-1c7e-51e804e41fa6_Focused_Construction_Site_Measurement.png"),
 6775985: ("Business Financial Management Knowledge Check", "80c8403-0da-5d5-f510-3387e33023e_Business_Financial_Management_Knowledge_Check.png"),
 6776057: ("Creative Strategy Planning Session (1)", "24d185-753d-7707-6eb0-053a55733dd_Creative_Strategy_Planning_Session_1_.png"),
 6775983: ("Warm Boutique Handshake Moment", "1675fe-18ba-56e-7ac-f7af315a3e75_Warm_Boutique_Handshake_Moment.png"),
 6775981: ("Sales Proposal in a Modern Office", "185fdb5-1030-a572-4f-eb4dc3dd6c_Sales_Proposal_in_a_Modern_Office.png"),
 6775980: ("Focused Business Planning Session", "4005825-c37e-bc03-8d7-b44eca15b2e0_Focused_Business_Planning_Session.png"),
 6775950: ("Capital & Funding Pathways Meeting", "a80b3cf-5b1-cc50-4a0-4350ec317413_Capital_Funding_Pathways_Meeting.png"),
 6775890: ("Focused Workshop Knowledge Check", "30f8158-f076-7541-15a-155234fe5e_Focused_Workshop_Knowledge_Check.png"),
 6775896: ("Storefront Opening Day Check-in", "80b4-6046-71a5-716c-58a3c67f48c_Storefront_Opening_Day_Check-in.png"),
 6775951: ("Collaborative Business Planning Workshop-2", "2e2ea0a-8848-6705-4366-061aca14d845_Collaborative_Business_Planning_Workshop-2.png"),
 6775892: ("Focused Review of an Important Notice", "a007a-23f-581-fafc-bfdf14a57_Focused_Review_of_an_Important_Notice.png"),
 6775893: ("Clean-Energy Opportunities Presentation", "40a2b-5220-deda-858-6430d2fcec1a_Clean-Energy_Opportunities_Presentation.png"),
 6775891: ("Renewable Energy Workforce Orientation", "beccb2-ed4e-aaa6-5d58-f26eefab3c3_Renewable_Energy_Workforce_Orientation.png"),
 6775895: ("Clean Energy Engineer at Work", "5f1b647-f20d-474d-d7b-c201fc118276_Clean_Energy_Engineer_at_Work.png"),
 6775894: ("Renewable Energy Site Briefing", "5a2d28-54a8-d180-6d38-66c2ba11aa_Renewable_Energy_Site_Briefing.png"),
 6776084: ("Solar Site Collaboration at Sunset", "fdf4ad-dd67-3ba-2435-b72a78eded_Solar_Site_Collaboration_at_Sunset.png"),
 6776086: ("Collaborative Office Consultation", "3e0ab7c-ad3d-d0cd-a13-7ed8a4fcbae_Collaborative_Office_Consultation.png"),
}
# Exact duplicate uploads (same file size and name as a copy above); not used.
DUPLICATES = {6775986: 6776054, 6775984: 6776055, 6775979: 6776053, 6775889: 6775950}
# lesson number ("R" = roadmap lesson) -> media_id
MAP = {"R": 6776087, 34: 6776088, 35: 6776058, 36: 6776089, 41: 6776052, 50: 6776056,
       57: 6776059, 59: 6775982, 61: 6776085, 68: 6776054, 69: 6776053, 70: 6776055, 71: 6775988,
       72: 6775985, 73: 6776057, 74: 6775983, 75: 6775981, 76: 6775980, 77: 6775950, 78: 6775890,
       79: 6775896, 80: 6775951, 81: 6775892, 82: 6775893, 83: 6775891, 84: 6775895, 86: 6775894,
       87: 6776084, 88: 6775950, 93: 6776086}

if __name__ == "__main__":
    assert set(MAP.values()) == set(PHOTOS), "every unique new photo is used"
    nums = sorted(k for k in MAP if k != "R")
    for a, b in zip(nums, nums[1:]):
        assert not (b == a + 1 and MAP[a] == MAP[b]), (a, b)
    rows, cards = [], []
    for k, mid in MAP.items():
        lid, title = (2202889294, "Your 24-Week Roadmap") if k == "R" else br.L[k]
        rows.append(dict(num=k, lesson_id=lid, title=title, media_id=mid, image=PHOTOS[mid][0]))
        label = "Roadmap" if k == "R" else f"Lesson {k}"
        cards.append(f"<figure><img loading='lazy' src='{CDN}{PHOTOS[mid][1]}' alt=''><figcaption><b>{label}</b> "
                     f"{html.escape(title)}<br><small>{html.escape(PHOTOS[mid][0])}</small></figcaption></figure>")
    here = Path(__file__).resolve().parent
    (here / "batch2-plan.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    page = ("<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>New photos preview</title><style>body{font-family:system-ui,sans-serif;margin:0;padding:16px;background:#fff;color:#1a1a1a}"
            "h1{font-size:1.3rem}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}"
            "figure{margin:0;border:1px solid #ddd;border-radius:8px;overflow:hidden}img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#eee}"
            "figcaption{padding:8px;font-size:.85rem;line-height:1.35}small{color:#666}</style></head><body>"
            f"<h1>New photos: proposed lesson matches ({len(rows)} lessons)</h1><p>29 unique photos uploaded on 2026-12-22. "
            "Capital &amp; Funding Pathways Meeting is used for two related lessons (77 and 88).</p><div class='g'>" + "".join(cards) + "</div></body></html>\n")
    (here / "PREVIEW-batch2-images.html").write_text(page, encoding="utf-8")
    print(len(rows), "placements")
