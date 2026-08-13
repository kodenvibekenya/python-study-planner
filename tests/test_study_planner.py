import copy
import unittest

import study_planner


TASKS = [
    {"topic": "Functions", "minutes": 30, "done": False, "tags": ["Core"]},
    {"topic": "Loops", "minutes": 45, "done": False, "tags": ["core", "Flow"]},
    {"topic": "Values", "minutes": 20, "done": True, "tags": ["Review"]},
    {"topic": "Files", "minutes": 20, "done": False, "tags": [" Practice "]},
]


class StudyPlannerTests(unittest.TestCase):
    def completed_call(self, function, *args, **kwargs):
        try:
            return function(*args, **kwargs)
        except NotImplementedError as error:
            self.fail(str(error))

    def test_todo_unfinished_topics_keeps_plan_order(self):
        result = self.completed_call(study_planner.unfinished_topics, TASKS)
        self.assertEqual(result, ["Functions", "Loops", "Files"])

    def test_todo_unique_tags_normalises_and_deduplicates(self):
        result = self.completed_call(study_planner.unique_tags, TASKS)
        self.assertEqual(result, {"core", "flow", "review", "practice"})

    def test_todo_total_minutes_can_include_or_exclude_done_tasks(self):
        self.assertEqual(
            self.completed_call(study_planner.total_minutes, TASKS), 95
        )
        self.assertEqual(
            self.completed_call(
                study_planner.total_minutes, TASKS, include_done=True
            ),
            115,
        )

    def test_todo_fit_session_selects_in_order_without_aliasing(self):
        original = copy.deepcopy(TASKS)
        selected = self.completed_call(study_planner.fit_session, TASKS, 55)
        self.assertEqual([task["topic"] for task in selected], ["Functions", "Files"])
        self.assertEqual(TASKS, original, "Fitting a session must not mutate tasks.")
        self.assertIsNot(selected[0], TASKS[0])
        self.assertIsNot(selected[0]["tags"], TASKS[0]["tags"])
        selected[0]["tags"].append("changed")
        self.assertEqual(TASKS, original, "Nested tag lists must also be copied.")

    def test_fit_session_supports_zero_minutes(self):
        self.assertEqual(self.completed_call(study_planner.fit_session, [], 0), [])

    def test_public_functions_reject_invalid_task_shapes(self):
        invalid_cases = (
            ("not a list", "tasks"),
            ([{"topic": "", "minutes": 10, "done": False, "tags": []}], "topic"),
            ([{"topic": "A", "minutes": 0, "done": False, "tags": []}], "minutes"),
            ([{"topic": "A", "minutes": 10, "done": "no", "tags": []}], "done"),
            ([{"topic": "A", "minutes": 10, "done": False, "tags": [""]}], "tags"),
        )
        for tasks, message in invalid_cases:
            with self.subTest(message=message):
                with self.assertRaisesRegex(ValueError, message):
                    study_planner.unfinished_topics(tasks)

    def test_options_require_their_documented_types(self):
        with self.assertRaisesRegex(ValueError, "include_done"):
            study_planner.total_minutes([], include_done=1)
        for value in (-1, 1.5, True):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "available_minutes"):
                    study_planner.fit_session([], value)


if __name__ == "__main__":
    unittest.main()

