"""Offline regression coverage for nullable numeric fields in API workout records."""

import unittest

from src.tools.format_tool import format_workouts_to_markup


class FormatToolNullNumericFieldsTests(unittest.TestCase):
    def test_nullable_assigned_set_fields_and_actual_zeroes_are_rendered(self):
        workouts = [
            {
                "workout_date": "2020-01-01",
                "title": "Nullable numeric fields",
                "completed": True,
                "assigned_exercises": [
                    {
                        "exercise": {"name": "Deadlift"},
                        "assigned_sets": [
                            {
                                "time": None,
                                "reps": None,
                                "sets": None,
                                "weight_type": "bodyweight",
                                "display_label": "3x5 @ 200",
                                "actual_sets": [
                                    {"sets": 0, "reps": 0, "weight": 0},
                                    {"sets": 2, "reps": 3, "weight": 4},
                                    {"sets": None, "reps": None, "weight": None},
                                ],
                            }
                        ],
                    },
                    {
                        "exercise": {"name": "Pushup"},
                        "assigned_sets": [
                            {
                                "time": None,
                                "reps": None,
                                "sets": None,
                                "weight_type": "RPE",
                                "display_label": "2x10 BW",
                            }
                        ],
                    },
                ],
            }
        ]

        markup = format_workouts_to_markup(workouts, coach_user_id=1)

        self.assertEqual(
            markup,
            "Workout Date: 2020-01-01\n"
            "Nullable numeric fields\n"
            "\n"
            "Deadlift\n"
            "3x5 @ 200\n"
            "(0x0 @ 0)\n"
            "(2x3 @ 4)\n"
            "(x @ )\n"
            "\n"
            "Pushup\n"
            "2x10 BW\n"
            "\n"
            "---\n",
        )


if __name__ == "__main__":
    unittest.main()
