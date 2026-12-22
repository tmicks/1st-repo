"""Temporary placeholder images for empty lesson, quiz and module image slots (proposed 2026-12-22).

Reuses photos already in the Kajabi media library. The 23 lesson images attached on 2026-12-17
are not touched. Reference collages, logos and the "Strategic Study with Open Bible" homepage
photo are excluded. Run: python3 program/images/placeholder_plan.py
"""
import html, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_roadmap as br

CDN = "https://kajabi-storefronts-production.kajabi-cdn.com/kajabi-storefronts-production/file-uploads/sites/2148887009/images/"
IMG = {  # key: (media_id, name, file)
 "A": (6621957, "Modern Sunlit Office Lounge Entrance", "b6768ac-478-c02b-51d8-004f4650802_Modern_Sunlit_Office_Lounge_Entrance.png"),
 "B": (6621955, "Collaborative Coaching Around the Tablet", "23ffab-b456-ff8-ebca-565e78d8816_Collaborative_Coaching_Around_the_Tablet.png"),
 "C": (6621958, "Stepping Stones to Business Growth", "5df8caf-632b-4baf-e04c-002304acb2e_Stepping_Stones_to_Business_Growth.png"),
 "D": (6621960, "Golden Shield Cybersecurity Workspace", "bd11062-6f31-c46c-7cc-bda0d758_Golden_Shield_Cybersecurity_Workspace.png"),
 "E": (6621959, "Golden Financial Checklist Workspace", "ce08f5-474-003a-dce1-76a1dee5e11_Golden_Financial_Checklist_Workspace.png"),
 "F": (6621956, "Luxury Black-and-Gold Office Desk", "e561648-0fbc-d7fe-15a-afe371eeb3c5_Luxury_Black-and-Gold_Office_Desk.png"),
 "G": (6623087, "Grocery Choices: Essentials or Extras", "b32c7d4-540c-bd72-deac-8fb56f51cc0_Grocery_Choices_Essentials_or_Extras_.png"),
 "H": (6623088, "Online Shopping at Home", "da348e-f3c4-7d8a-f2e-fb2d8a7fd368_Online_Shopping_at_Home.png"),
 "I": (6621726, "Knowledge Check: Understanding Money", "fbe2ed5-0d26-6566-62a2-d66e17e538e3_Knowledge_Check_Understanding_Money.png"),
 "J": (6621700, "Legacy Blueprint: Checking & Savings", "14735a-4cd0-bf21-de63-d7d2675406f_Legacy_Blueprint_Checking_Savings.png"),
 "K": (6621727, "The Legacy Blueprint Banking Setup", "652baf-8e08-4bf-0ef1-0da280e4577_The_Legacy_Blueprint_Banking_Setup.png"),
 "L": (6621725, "Establishing Banking Relationships", "4c6b5-f1a2-035e-b051-4e4283a5f7a_Establishing_Banking_Relationships.png"),
 "N": (6621734, "Building a Monthly Budget", "7a70847-b521-a7d0-e23d-87ed4f44a000_Building_a_Monthly_Budget.png"),
 "O": (6621736, "Tracking Expenses Workspace", "e6e3f4e-73e3-530-0c2d-4e6253c46004_Tracking_Expenses_Workspace.png"),
 "P": (6621735, "Managing Cash Flow Workspace", "f4ee55a-2b1c-fb5-b482-17082ab15_Managing_Cash_Flow_Workspace.png"),
 "Q": (6623083, "Kitchen Budgeting During Sink Repair", "eed6a27-a280-4b8-8eea-e20421e7866_Kitchen_Budgeting_During_Sink_Repair.png"),
 "R": (6623090, "Joyful Garden Watering Moment", "6e56b60-f178-0325-8738-bbe812dd33e_Joyful_Garden_Watering_Moment.png"),
 "S": (6623089, "Hiker's Mountain Sunrise Vista", "478f58-eb3-f8a5-a300-54523bad333c_Hiker_s_Mountain_Sunrise_Vista.png"),
 "T": (6623086, "Focused Woman Planning at Home", "dfb6f87-53c3-62b8-481a-fe01b60a810b_Focused_Woman_Planning_at_Home.png"),
 "U": (6623085, "Construction Worker Reviewing Checklist", "a00ded-d88-406b-2d25-010458dee3e7_Construction_Worker_Reviewing_Checklist.png"),
 "V": (6623084, "Strategic Planning in a Bright Office", "02f8f53-5b01-e652-af4a-e3b82a6b4ae_Strategic_Planning_in_a_Bright_Office.png"),
 "W": (6623081, "Focused Document Review at the Office", "07856c3-01b3-f3a-386a-8bcb0deff476_Focused_Document_Review_at_the_Office.png"),
 "X": (6623082, "Focused Library Study Session", "345f-b75-8bef-2a37-403ec623e0fb_Focused_Library_Study_Session.png"),
 "H1": (6319214, "Establish: Building a Strong Foundation (homepage photo)", "6620bff-7ac-c31b-b4ef-2fcc5dd01fa3_Establish_Building_a_Strong_Foundation_1_.png"),
 "H2": (6319331, "Craftsman Drilling a Wooden Frame (homepage photo)", "1e2c06-5c41-837-8ddd-2284f11f_Craftsman_Drilling_a_Wooden_Frame.png"),
 "H3": (6324282, "Golden Hour Walk to the Modern Home (homepage photo)", "2daa2f-78a3-b2ad-8c4-5c060706e0_Golden_Hour_Walk_to_the_Modern_Home.png"),
}
# Modules and submodules (Kajabi "Category", image slot poster_image)
MODULES = [
 (2161111452, "START HERE — Welcome to Legacy Work", "A"),
 (2161111459, "STEP 1 — THINK: Financial Literacy", "N"),
 (2161111460, "THINK › Module 1: Understanding Money", "G"),
 (2161111461, "THINK › Module 2: Banking", "J"),
 (2161111462, "THINK › Module 3: Budgeting and Cash Flow", "O"),
 (2161111463, "THINK › Module 4: Savings and Financial Goals", "R"),
 (2161111464, "THINK › THINK Checkpoint: Deliverables", "E"),
 (2161111470, "STEP 2 — ESTABLISH: Credit and Housing", "H1"),
 (2161111471, "ESTABLISH › Module 1: Understanding Credit", "W"),
 (2161111472, "ESTABLISH › Module 2: Credit Improvement Education", "T"),
 (2161111473, "ESTABLISH › Module 3: Housing Positioning", "H3"),
 (2161111474, "ESTABLISH › Module 4: Financial Stability", "Q"),
 (2161111475, "ESTABLISH › ESTABLISH Checkpoint: Deliverables", "U"),
 (2161111480, "STEP 3 — BUILD: Entrepreneurship and Economic Participation", "C"),
 (2161111481, "BUILD › Module 1: Entrepreneurial Foundations", "V"),
 (2161111482, "BUILD › Module 2: Starting a Business", "F"),
 (2161111483, "BUILD › Module 3: Business Credit and Financial Management", "P"),
 (2161111484, "BUILD › Module 4: Business Growth", "B"),
 (2161111485, "BUILD › BUILD Checkpoint: Deliverables", "U"),
 (2161111486, "OPTIONAL SPECIALIZATION — EEP → EEC", "H2"),
 (2161111487, "COMPLETE YOUR LEGACY BLUEPRINT", "S"),
]
# Quiz items (Kajabi "Post", poster_image): same photo as their module, for a consistent look.
QUIZZES = [
 (2202846786, "Quiz: Understanding Money", "G"), (2202846087, "Quiz: Banking", "J"),
 (2202846189, "Quiz: Budgeting and Cash Flow", "O"), (2202846469, "Quiz: Savings and Goals", "R"),
 (2202846572, "Quiz: Understanding Credit", "W"), (2202846579, "Quiz: Credit Improvement", "T"),
 (2202846614, "Quiz: Housing Positioning", "H3"), (2202846649, "Quiz: Financial Stability", "Q"),
 (2202846685, "Quiz: Entrepreneurial Foundations", "V"), (2202846730, "Quiz: Starting a Business", "F"),
 (2202846760, "Quiz: Business Financial Management", "P"), (2202846772, "Quiz: Business Growth", "B"),
]
# Lessons with no image (by lesson number; "R" = the roadmap lesson). Knowledge Check lessons use the study photo.
LESSONS = {
 7:"I", 8:"O", 14:"F", 20:"T", 21:"X", 26:"X", "R":"V",
 30:"E", 31:"N", 32:"H", 33:"W", 34:"Q", 35:"X",
 36:"T", 37:"W", 38:"F", 39:"R", 40:"V", 41:"X",
 42:"C", 43:"H3", 44:"N", 45:"B", 46:"H1", 47:"W", 48:"X",
 49:"F", 50:"K", 51:"Q", 52:"E", 53:"S", 54:"X", 55:"U", 56:"V",
 57:"C", 58:"B", 59:"V", 60:"P", 61:"X",
 62:"F", 63:"W", 64:"L", 65:"D", 66:"X",
 67:"E", 68:"O", 69:"H2", 70:"P", 71:"U", 72:"X",
 73:"B", 74:"A", 75:"F", 76:"V", 77:"L", 78:"X", 79:"U", 80:"C",
 81:"F", 82:"H3", 83:"B", 84:"H2", 85:"W", 86:"U", 87:"C", 88:"L", 89:"V",
 90:"F", 91:"E", 92:"S", 93:"B",
}
# Images already on lessons (2026-12-17), used to avoid the same photo on two lessons in a row.
EXISTING = {1:"A",2:"B",3:"C",4:"D",5:"E",6:"F",9:"G",10:"H",11:"I",12:"J",13:"K",15:"L",16:"M",
            17:"N",18:"O",19:"P",22:"Q",23:"R",24:"S",25:"T",27:"U",28:"V",29:"W"}


def rows():
    out = []
    for mid, title, k in MODULES:
        out.append(dict(kind="Module", surface_type="Category", surface_id=mid, title=title, key=k))
    for qid, title, k in QUIZZES:
        out.append(dict(kind="Quiz", surface_type="Post", surface_id=qid, title=title, key=k))
    for n, k in LESSONS.items():
        lid, title = (2202889294, "Your 24-Week Roadmap") if n == "R" else br.L[n]
        out.append(dict(kind="Lesson", surface_type="Post", surface_id=lid, title=title, key=k, num=n))
    for r in out:
        r["media_id"], r["image"], _ = IMG[r["key"]]
    return out


def check():
    allk = dict(EXISTING); allk.update({n: k for n, k in LESSONS.items() if n != "R"})
    assert sorted(allk) == list(range(1, 94)), "every lesson 1-93 must have an image after this"
    for n in range(1, 93):
        assert allk[n] != allk[n + 1], f"same photo on lessons {n} and {n+1}"
    assert len(MODULES) == 21 and len(QUIZZES) == 12 and len(LESSONS) == 71


def preview(rs):
    cards = []
    for r in rs:
        label = r["kind"] + (f" {r['num']}" if r.get("num") not in (None, "R") else "")
        cards.append(f"<figure><img loading='lazy' src='{CDN}{IMG[r['key']][2]}' alt=''><figcaption>"
                     f"<b>{html.escape(label)}</b> {html.escape(r['title'])}<br><small>{html.escape(r['image'])}</small>"
                     "</figcaption></figure>")
    return ("<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>Placeholder images preview</title><style>body{font-family:system-ui,sans-serif;margin:0;padding:16px;background:#fff;color:#1a1a1a}"
            "h1{font-size:1.3rem}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}"
            "figure{margin:0;border:1px solid #ddd;border-radius:8px;overflow:hidden}img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#eee}"
            "figcaption{padding:8px;font-size:.85rem;line-height:1.35}small{color:#666}</style></head><body>"
            f"<h1>Proposed placeholder images ({len(rs)} spots)</h1><p>21 module and submodule covers, 12 quizzes, 71 lessons. Photos repeat until your new uploads replace them.</p>"
            "<div class='g'>" + "".join(cards) + "</div></body></html>\n")


if __name__ == "__main__":
    check()
    rs = rows()
    here = Path(__file__).resolve().parent
    (here / "placeholder-plan.json").write_text(json.dumps(rs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (here / "PREVIEW-placeholder-images.html").write_text(preview(rs), encoding="utf-8")
    from collections import Counter
    c = Counter(r["image"] for r in rs)
    print(len(rs), "placements;", len(c), "photos; most reused:", c.most_common(4))
