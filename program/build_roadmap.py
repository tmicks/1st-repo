"""Builds program/roadmap.json: the 24-week Legacy Blueprint roadmap.

It maps every existing Kajabi lesson (by its real lesson ID) to a suggested week, and
adds the activities the instructions call for that don't exist yet (marked
content_status = "new_content_needed"). Existing lessons are referenced, never changed.

Run:  python3 program/build_roadmap.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

DELIVERY_TYPES = {
    "digital_lesson": "Digital Lesson",
    "reading_resource": "Reading/Resource",
    "worksheet": "Worksheet",
    "independent_activity": "Independent Activity",
    "real_world_assignment": "Real-World Assignment",
    "recorded_virtual": "Recorded Virtual Learning",
    "scheduled_virtual_session": "Scheduled Virtual Session (Legacy Work Connect)",
    "in_person_finance_team": "In-Person Finance Team Session",
    "knowledge_check": "Knowledge Check",
    "reflection_goal_setting": "Reflection/Goal Setting",
}
SCHEDULED_TYPES = {"scheduled_virtual_session", "in_person_finance_team"}

# Existing Kajabi lessons: number in course order (quizzes excluded), lesson ID, title.
L = {
    1: (2201899235, "Welcome to Legacy Work"), 2: (2202629746, "Your Program & Support"),
    3: (2201899236, "How The Legacy Blueprint Works"), 4: (2201899237, "Protecting Your Privacy"),
    5: (2201899238, "Financial Intelligence Assessment"), 6: (2201899239, "Your Legacy Blueprint Portfolio"),
    7: (2201899249, "How Money Works"), 8: (2201899250, "Income and Expenses"),
    9: (2201899251, "Needs Versus Wants"), 10: (2201899252, "Financial Decision-Making"),
    11: (2201899253, "Knowledge Check: Understanding Money"),
    12: (2201899254, "Checking and Savings Accounts"), 13: (2201899255, "Direct Deposit"),
    14: (2201899256, "Banking Fees"), 15: (2201899257, "Establishing Banking Relationships"),
    16: (2201899258, "Knowledge Check: Banking"),
    17: (2201899259, "Building a Monthly Budget"), 18: (2201899260, "Tracking Expenses"),
    19: (2201899261, "Managing Cash Flow"), 20: (2201899262, "Financial Priorities"),
    21: (2201899263, "Knowledge Check: Budgeting and Cash Flow"),
    22: (2201899264, "Emergency Savings"), 23: (2201899265, "Savings Strategies"),
    24: (2201899266, "Short- and Long-Term Goals"), 25: (2201899267, "Financial Action Planning"),
    26: (2201899268, "Knowledge Check: Savings and Goals"),
    27: (2201899269, "THINK Deliverables Checklist"), 28: (2201899270, "Personal Financial Action Plan"),
    29: (2201899281, "Credit Reports"), 30: (2201899282, "Credit Scores"),
    31: (2201899283, "Payment History"), 32: (2201899284, "Credit Utilization"),
    33: (2201899285, "Credit Inquiries"), 34: (2201899286, "Understanding Debt"),
    35: (2201899287, "Knowledge Check: Understanding Credit"),
    36: (2201899288, "Reviewing Your Credit Reports"),
    37: (2201899289, "Identifying Potentially Inaccurate or Incomplete Information"),
    38: (2201899290, "Understanding Appropriate Dispute Procedures"),
    39: (2201899291, "Responsible Credit-Building"), 40: (2201899292, "Developing Your Credit Action Plan"),
    41: (2201899293, "Knowledge Check: Credit Improvement"),
    42: (2201899294, "Choose Your Path: Homebuyer or Leasing Preparation"),
    43: (2201899295, "Renting Versus Homeownership"), 44: (2201899296, "Housing Affordability"),
    45: (2201899297, "Leasing Preparation"), 46: (2201899298, "First-Time Homebuyer Education"),
    47: (2201899299, "Understanding the Mortgage Process"),
    48: (2201899300, "Knowledge Check: Housing Positioning"),
    49: (2201899301, "Employment and Income Documentation"), 50: (2201899302, "Payroll and Benefits"),
    51: (2201899303, "Debt Management"), 52: (2201899304, "Financial Organization"),
    53: (2201899305, "Long-Term Stability Planning"),
    54: (2201899306, "Knowledge Check: Financial Stability"),
    55: (2201899307, "ESTABLISH Deliverables Checklist"), 56: (2201899308, "Financial Stability Action Plan"),
    57: (2201899318, "Identifying Business Opportunities"), 58: (2201899319, "Understanding Customers"),
    59: (2201899320, "Business Models"), 60: (2201899321, "Revenue Generation"),
    61: (2201899322, "Knowledge Check: Entrepreneurial Foundations"),
    62: (2201899323, "Business Structure Education"), 63: (2201899324, "EIN and Business Documentation"),
    64: (2201899325, "Business Banking"), 65: (2201899326, "Insurance and Compliance Education"),
    66: (2201899327, "Knowledge Check: Starting a Business"),
    67: (2201899328, "Business Credit Education"), 68: (2201899329, "Bookkeeping"),
    69: (2201899330, "Invoicing"), 70: (2201899331, "Business Cash Flow"),
    71: (2201899332, "Pricing and Estimating"),
    72: (2201899333, "Knowledge Check: Business Financial Management"),
    73: (2201899334, "Marketing"), 74: (2201899335, "Customer Development"), 75: (2201899336, "Sales"),
    76: (2201899337, "Business Planning"), 77: (2201899338, "Capital and Funding Pathways"),
    78: (2201899339, "Knowledge Check: Business Growth"),
    79: (2201899340, "BUILD Deliverables Checklist"), 80: (2201899341, "Economic Opportunity Plan"),
    81: (2201899349, "Important Notice: About This Specialization"),
    82: (2201899350, "Clean-Energy Business Opportunities"),
    83: (2201899351, "EEP and EEC Program Orientation"), 84: (2201899352, "Contractor Development"),
    85: (2201899353, "Business Documentation"), 86: (2201899354, "Capacity Development"),
    87: (2201899355, "Business Opportunity Identification"), 88: (2201899356, "Business Capital Pathways"),
    89: (2201899357, "Your EEP → EEC Business Development Roadmap"),
    90: (2201899358, "Assemble Your Legacy Blueprint"), 91: (2201899359, "Progress Review"),
    92: (2201899360, "OWN: Your Long-Term Path"), 93: (2201899361, "Continued Support and Follow-Up"),
}
# Kajabi quiz items placed after each Knowledge Check lesson (lesson number -> quiz item ID).
QUIZ = {11: 2202846786, 16: 2202846087, 21: 2202846189, 26: 2202846469, 35: 2202846572,
        41: 2202846579, 48: 2202846614, 54: 2202846649, 61: 2202846685, 66: 2202846730,
        72: 2202846760, 78: 2202846772}
# Deliverables that staff verify (existing staff-review workflow: step action plans and final Blueprint).
VERIFY = {28, 56, 80, 90}
# Reflection / goal-setting lessons.
REFLECT = {24, 25, 40, 53, 92}

STEPS = [
    {"id": "start", "title": "START HERE: Program Orientation", "required": True, "order": 0},
    {"id": "think", "title": "STEP 1: THINK, Financial Literacy & Financial Foundation", "required": True, "order": 1},
    {"id": "establish", "title": "STEP 2: ESTABLISH, Credit, Housing & Financial Stability", "required": True, "order": 2},
    {"id": "build", "title": "STEP 3: BUILD, Entrepreneurship & Economic Participation", "required": True, "order": 3},
    {"id": "eep_eec", "title": "OPTIONAL SPECIALIZATION: EEP → EEC", "required": False, "order": 4},
    {"id": "complete", "title": "COMPLETE YOUR LEGACY BLUEPRINT", "required": True, "order": 5},
]

# week, step, title, focus, existing lesson numbers, extra (new) activities
# extra activity: (title, delivery_type, required, verification_required, description)
WEEKS = [
    (0, "start", "Program Orientation", "Get set up and establish your starting point.",
     [1, 2, 3, "roadmap", 4, 5, 6], []),
    (1, "think", "Understanding Money", "Where your money comes from and where it goes.",
     [7, 8, 9, 10, 11], [
        ("Spending reflection", "reflection_goal_setting", True, False,
         "Look back at last month's spending and note one pattern you want to change."),
     ]),
    (2, "think", "Banking Basics", "Choosing and using bank accounts well.",
     [12, 13, 14, 15, 16], [
        ("Compare banking options", "real_world_assignment", True, False,
         "Compare fees, minimums and features of two or three accounts you could use. No account numbers."),
     ]),
    (3, "think", "Budgeting and Cash Flow", "Building a budget that matches real life.",
     [17, 18, 19, 20, 21], [
        ("Create a personal budget", "worksheet", True, False,
         "Complete a one-month budget using your net income and rounded expenses."),
        ("Supplemental: Buying a vehicle and total cost of ownership", "reading_resource", False, False,
         "Optional resource: purchase price, insurance, fuel, maintenance and financing together."),
     ]),
    (4, "think", "Savings and Financial Goals", "Building a cushion and setting goals you can reach.",
     [22, 23, 24, 25, 26], [
        ("Create a savings goal and action plan", "worksheet", True, False,
         "Set one SMART savings goal with an amount, date and weekly step."),
        ("Supplemental: Retirement planning basics", "reading_resource", False, False,
         "Optional resource: why starting early matters and common account types."),
        ("Supplemental: Higher education cost planning", "reading_resource", False, False,
         "Optional resource: estimating education costs and common ways to pay for them."),
     ]),
    (5, "think", "Protecting and Managing Personal Finances", "Keeping your money and identity safe.",
     [], [
        ("Personal financial security", "digital_lesson", True, False,
         "Habits that protect your accounts: strong passwords, alerts and checking statements."),
        ("Identity theft prevention and response", "digital_lesson", True, False,
         "Warning signs, prevention steps and what to do if it happens (IdentityTheft.gov)."),
        ("Mobile banking safety", "digital_lesson", True, False,
         "Using banking apps safely: official apps, public Wi-Fi, scams by text and phone."),
        ("Household financial emergencies", "digital_lesson", True, False,
         "Planning for job loss, medical bills and urgent repairs."),
        ("Personal financial protection activity", "independent_activity", True, False,
         "Set up at least two protections, such as account alerts or a credit freeze, and note which ones."),
     ]),
    (6, "think", "Personal Financial Foundation", "Review THINK and complete your action plan.",
     [27, 28], [
        ("THINK progress checkpoint", "scheduled_virtual_session", True, False,
         "Legacy Work Connect check-in to review your THINK progress. Schedule to be announced."),
     ]),
    (7, "establish", "Understanding Credit", "How credit reports and scores work.",
     [29, 30, 31, 32, 33, 34, 35], [
        ("Credit concepts activity", "independent_activity", True, False,
         "Explain the main score factors in your own words, with one example each."),
     ]),
    (8, "establish", "Credit Improvement and Debt Management", "Reviewing reports and planning improvements.",
     [36, 37, 38, 39, 40, 41], []),
    (9, "establish", "Housing Options and Preparation", "Choosing between renting and buying.",
     [42, 43, 44, 45], [
        ("Housing options comparison", "worksheet", True, False,
         "Compare two housing options by total monthly cost and up-front cost."),
     ]),
    (10, "establish", "Homebuyer Preparation", "What it takes to prepare for buying a home.",
     [46, 47, 48], [
        ("Down payments and closing costs", "reading_resource", True, False,
         "What down payments and closing costs are, and where to find assistance programs."),
        ("Homebuyer preparation checklist", "worksheet", True, False,
         "Check off the documents and steps that apply to you."),
        ("Supplemental: Mortgage costs and financing considerations", "reading_resource", False, False,
         "Optional resource: interest, PMI, taxes, insurance and loan types."),
        ("Supplemental: Mortgage modifications and available options", "reading_resource", False, False,
         "Optional resource: what to do if a mortgage payment becomes hard to make."),
     ]),
    (11, "establish", "Financial Stability", "Organizing income, benefits and debt.",
     [49, 50, 51, 52, 53, 54], [
        ("Household financial planning", "worksheet", True, False,
         "Map your household's monthly obligations and due dates."),
        ("Supplemental: Employer retirement accounts and investing at work", "reading_resource", False, False,
         "Optional resource: 401(k)/403(b) basics and employer matches."),
        ("Supplemental: Vehicle financing and its effect on household budgets", "reading_resource", False, False,
         "Optional resource: how a car loan payment fits into a monthly budget."),
     ]),
    (12, "establish", "Financial Stability and Housing Action Plan", "Review ESTABLISH and complete your action plan.",
     [55, 56], [
        ("Housing or leasing action plan", "reflection_goal_setting", True, False,
         "Set your next housing step, with a date and the documents you'll need."),
        ("Supplemental: Retirement and long-term financial stability", "reading_resource", False, False,
         "Optional resource: connecting today's stability to long-term security."),
        ("ESTABLISH progress checkpoint", "scheduled_virtual_session", True, False,
         "Legacy Work Connect check-in to review your ESTABLISH progress. Schedule to be announced."),
     ]),
    (13, "build", "Entrepreneurial Foundations", "Finding and testing a business idea.",
     [57, 58, 59, 60, 61], [
        ("Identify a business opportunity", "independent_activity", True, False,
         "Write down one opportunity where your skills meet a real customer problem."),
     ]),
    (14, "build", "Starting a Business", "Setting up a business correctly.",
     [62, 63, 64, 65, 66], [
        ("Business setup research", "real_world_assignment", True, False,
         "Look up the registration steps and licenses that apply where you live."),
        ("Supplemental: Small business banking services", "reading_resource", False, False,
         "Optional resource: business checking, merchant services and online banking tools."),
     ]),
    (15, "build", "Business Planning", "Turning an idea into a plan.",
     [76], [
        ("Business concepts, objectives and operations", "digital_lesson", True, False,
         "Defining what the business does, for whom, its goals and how it will operate."),
        ("Develop an initial business concept", "worksheet", True, False,
         "One page: offer, customer, problem solved, price and first steps."),
     ]),
    (16, "build", "Business Financial Management", "Keeping business money organized.",
     [67, 68, 69, 70, 71, 72], [
        ("Create a basic business financial plan", "worksheet", True, False,
         "Estimate monthly revenue, costs and the price you need to charge."),
        ("Supplemental: Business financial emergencies", "reading_resource", False, False,
         "Optional resource: building reserves and planning for slow months."),
     ]),
    (17, "build", "Business Financial Statements", "Reading the three core financial statements.",
     [], [
        ("Balance sheets", "digital_lesson", True, False, "Assets, liabilities and owner's equity."),
        ("Profit and loss statements", "digital_lesson", True, False, "Revenue, expenses and net profit over a period."),
        ("Cash flow statements", "digital_lesson", True, False, "Where cash came from and where it went."),
        ("Practice reviewing business financial statements", "worksheet", True, False,
         "Answer questions about a sample set of statements."),
     ]),
    (18, "build", "Business Credit and Capital", "Understanding business credit and funding options.",
     [77], [
        ("Business credit applications and lender documentation", "digital_lesson", True, False,
         "What lenders ask for and how to prepare it."),
        ("Credit cards, lines of credit, loans and SBA financing", "digital_lesson", True, False,
         "How common business financing types differ, including SBA-backed loans."),
        ("Explore appropriate capital pathways", "independent_activity", True, False,
         "List two capital options that could fit your business stage, and what each requires."),
     ]),
    (19, "build", "Business Growth and Operations", "Reaching customers and growing steadily.",
     [73, 74, 75, 78], [
        ("Business operations and growth planning", "digital_lesson", True, False,
         "Day-to-day operations and planning growth you can sustain."),
        ("Develop a customer acquisition approach", "worksheet", True, False,
         "Write your message and the first three ways you'll reach customers."),
     ]),
    (20, "build", "Business Readiness and Economic Opportunity", "Review BUILD and complete your action plan.",
     [79, 80], [
        ("Business readiness checklist", "worksheet", True, False,
         "Check which setup, financial and planning steps are done."),
        ("BUILD progress checkpoint", "scheduled_virtual_session", True, False,
         "Legacy Work Connect check-in to review your BUILD progress. Schedule to be announced."),
     ]),
    (21, "eep_eec", "EEP: Clean-Energy Business Opportunities", "Exploring the EEP pathway first.",
     [81, 82, 83, 85], []),
    (22, "eep_eec", "EEC: Contractor Development and Capacity", "Moving on to the EEC pathway.",
     [84, 86, 87, 88, 89], []),
    (23, "complete", "Progress Review and Portfolio", "Review everything you've done.",
     [90, 91], [
        ("Outstanding activity review", "independent_activity", True, False,
         "List anything not yet completed and plan when you'll finish it."),
    ]),
    (24, "complete", "Long-Term Planning and Continued Support", "Your next steps and the OWN philosophy.",
     [92, 93], [
        ("Final personal action plan", "reflection_goal_setting", True, False,
         "Your financial, housing and (if applicable) business goals for the next 12 months."),
     ]),
]


# The roadmap lesson itself (added 2026-12-18 as a draft, after "How The Legacy Blueprint Works").
ROADMAP_LESSON = (2202889294, "Your 24-Week Roadmap")

# Extra lines shown under a week in the student roadmap. Each one restates what an
# existing lesson already asks students to do; none of them is new curriculum.
WEEK_NOTES = {
    15: [
        ("In this lesson", "Complete the Business Plan (Lean Format) template, using the work you saved "
                           "from earlier BUILD lessons."),
        ("Tip", "The template includes a marketing and sales plan, which Week 19 covers. Start your draft "
                "now and finish that section after Week 19."),
        ("Deliverable", "Business Plan, saved in your portfolio. Bring it to your BUILD step review with "
                        "Legacy Work staff."),
    ],
    18: [
        ("In this lesson", "Identify two funding sources that may fit your business and list what each "
                           "typically asks for, such as a business plan, financial statements or a credit "
                           "review. Then contact a free advising resource (SBDC or SCORE) to schedule a "
                           "consultation."),
        ("Deliverable", "Funding Pathways Worksheet, saved in your portfolio."),
        ("Builds on", "Business Credit Education and your Business Credit Action Plan from Week 16."),
    ],
}


def roadmap_lesson_activity(week, step):
    lid, title = ROADMAP_LESSON
    return {
        "id": f"lesson-{lid}", "title": title, "step": step, "week": week,
        "delivery_type": "reading_resource", "required": True, "pacing": "self_paced",
        "kajabi_lesson_id": lid, "lesson_number": None,
        "verification_required": False, "content_status": "existing",
        "note": "Draft in Kajabi until the owner approves publishing.",
    }


def lesson_activity(n, week, step):
    if n == "roadmap":
        return roadmap_lesson_activity(week, step)
    lid, title = L[n]
    if title.startswith("Knowledge Check"):
        dtype = "knowledge_check"
    elif n in REFLECT:
        dtype = "reflection_goal_setting"
    else:
        dtype = "digital_lesson"
    a = {
        "id": f"lesson-{lid}", "title": title, "step": step, "week": week,
        "delivery_type": dtype, "required": step != "eep_eec", "pacing": "self_paced",
        "kajabi_lesson_id": lid, "lesson_number": n,
        "verification_required": n in VERIFY, "content_status": "existing",
    }
    if n in QUIZ:
        a["kajabi_quiz_item_id"] = QUIZ[n]
    return a


def build():
    weeks, activities = [], []
    for wk, step, title, focus, nums, extras in WEEKS:
        ids = []
        for n in nums:
            a = lesson_activity(n, wk, step)
            activities.append(a); ids.append(a["id"])
        for i, (t, dtype, req, ver, desc) in enumerate(extras, 1):
            a = {
                "id": f"w{wk:02d}-new-{i}", "title": t, "description": desc, "step": step, "week": wk,
                "delivery_type": dtype, "required": req if step != "eep_eec" else False,
                "pacing": "scheduled" if dtype in SCHEDULED_TYPES else "self_paced",
                "kajabi_lesson_id": None, "verification_required": ver,
                "content_status": "new_content_needed",
            }
            activities.append(a); ids.append(a["id"])
        wobj = {"week": wk, "step": step, "title": title, "focus": focus, "activity_ids": ids}
        if wk in WEEK_NOTES:
            wobj["roadmap_notes"] = [{"label": a, "text": b} for a, b in WEEK_NOTES[wk]]
        weeks.append(wobj)
    return {
        "program": "The Legacy Blueprint",
        "note": "Suggested learning sequence, not deadlines. Students stay self-paced except for scheduled sessions.",
        "delivery_types": DELIVERY_TYPES,
        "statuses": ["not_started", "in_progress", "completed", "awaiting_verification", "scheduled"],
        "steps": STEPS, "weeks": weeks, "activities": activities,
        "own_philosophy": "OWN is the long-term destination and philosophy of the program, not a required fourth step.",
    }


if __name__ == "__main__":
    data = build()
    (HERE / "roadmap.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    new = sum(a["content_status"] == "new_content_needed" for a in data["activities"])
    print(f"weeks={len(data['weeks'])} activities={len(data['activities'])} new_content_needed={new}")
