import unittest

import pandas as pd

from utils.validation import validate_survey_testing_input


class SurveyConditionsTests(unittest.TestCase):
    def setUp(self):
        self.rows = pd.DataFrame(
            [
                (filename, condition, f"https://example.org/{condition}/{filename}")
                for filename in ("file1.wav", "file10.wav")
                for condition in ("ref", "anchor", "codec")
            ],
            columns=["clip", "condition", "resource_link"],
        )

    def test_shared_prefix_does_not_supply_missing_condition(self):
        for condition in ("ref", "anchor", "codec"):
            with self.subTest(condition=condition):
                missing = (self.rows["clip"] == "file1.wav") & (self.rows.condition == condition)
                with self.assertRaisesRegex(AssertionError, f"File 'file1' is missing '{condition}'"):
                    validate_survey_testing_input(self.rows[~missing], "clip")

    def test_complete_conditions_with_shared_prefix(self):
        validate_survey_testing_input(self.rows, "clip")
