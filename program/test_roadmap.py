import json
import unittest
from pathlib import Path

import build_roadmap as br

DATA = br.build()
ACTS = {a["id"]: a for a in DATA["activities"]}


class RoadmapTests(unittest.TestCase):
    def test_json_file_matches_builder(self):
        on_disk = json.loads((Path(br.__file__).parent / "roadmap.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, DATA, "roadmap.json is stale; run build_roadmap.py")

    def test_every_existing_lesson_used_exactly_once(self):
        used = [a["lesson_number"] for a in DATA["activities"]
                if a["content_status"] == "existing" and a["lesson_number"] is not None]
        self.assertEqual(sorted(used), list(range(1, 94)))

    def test_week_numbers_and_steps(self):
        self.assertEqual([w["week"] for w in DATA["weeks"]], list(range(0, 25)))
        expected = {"think": range(1, 7), "establish": range(7, 13), "build": range(13, 21),
                    "eep_eec": range(21, 23), "complete": range(23, 25)}
        for w in DATA["weeks"][1:]:
            self.assertIn(w["week"], expected[w["step"]])

    def test_each_week_has_activities_that_point_back(self):
        for w in DATA["weeks"]:
            self.assertTrue(w["activity_ids"])
            for aid in w["activity_ids"]:
                self.assertEqual(ACTS[aid]["week"], w["week"])

    def test_knowledge_checks_and_quizzes(self):
        kcs = [a for a in DATA["activities"] if a["delivery_type"] == "knowledge_check"]
        self.assertEqual(sorted(a["lesson_number"] for a in kcs), sorted(br.QUIZ))
        for a in kcs:
            self.assertEqual(a["kajabi_quiz_item_id"], br.QUIZ[a["lesson_number"]])

    def test_delivery_types_valid_and_scheduled_flag(self):
        for a in DATA["activities"]:
            self.assertIn(a["delivery_type"], br.DELIVERY_TYPES)
            self.assertEqual(a["pacing"] == "scheduled", a["delivery_type"] in br.SCHEDULED_TYPES)

    def test_eep_eec_optional_and_ordered(self):
        steps = {s["id"]: s for s in DATA["steps"]}
        self.assertFalse(steps["eep_eec"]["required"])
        self.assertIn("EEP → EEC", steps["eep_eec"]["title"])
        self.assertNotIn("EEC → EEP", steps["eep_eec"]["title"])
        for a in DATA["activities"]:
            if a["step"] == "eep_eec":
                self.assertFalse(a["required"])
        weeks = {w["week"]: w for w in DATA["weeks"]}
        self.assertTrue(weeks[21]["title"].startswith("EEP"))
        self.assertTrue(weeks[22]["title"].startswith("EEC"))

    def test_roadmap_lesson_follows_how_blueprint_works(self):
        ids = DATA["weeks"][0]["activity_ids"]
        self.assertEqual(ids.index("lesson-2202889294"), ids.index("lesson-2201899236") + 1)

    def test_knowledge_check_comes_after_its_module_lessons(self):
        # Course modules (lesson numbers) each ending in a knowledge check.
        modules = [range(7, 12), range(12, 17), range(17, 22), range(22, 27), range(29, 36),
                   range(36, 42), range(42, 49), range(49, 55), range(57, 62), range(62, 67),
                   range(67, 73), range(73, 79)]
        week_of = {a["lesson_number"]: a["week"] for a in DATA["activities"] if a.get("lesson_number")}
        for mod in modules:
            kc = mod[-1]
            self.assertTrue(br.L[kc][1].startswith("Knowledge Check"))
            for n in mod:
                self.assertLessEqual(week_of[n], week_of[kc], (n, kc))
        self.assertEqual(week_of[26], 4)  # Knowledge Check: Savings and Goals

    def test_own_is_not_a_required_step(self):
        self.assertNotIn("own", {s["id"] for s in DATA["steps"]})

    def test_new_content_has_no_kajabi_id(self):
        for a in DATA["activities"]:
            if a["content_status"] == "new_content_needed":
                self.assertIsNone(a["kajabi_lesson_id"])
                self.assertTrue(a["description"])

    def test_no_outcome_promises(self):
        banned = ["guarantee", "will increase your score", "remove negative", "approved for"]
        text = json.dumps(DATA).lower()
        for b in banned:
            self.assertNotIn(b, text)

    def test_statuses(self):
        self.assertEqual(DATA["statuses"],
                         ["not_started", "in_progress", "completed", "awaiting_verification", "scheduled"])


if __name__ == "__main__":
    unittest.main()
