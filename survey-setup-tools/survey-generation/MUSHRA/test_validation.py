import unittest

import pandas as pd

from survey.survey_preparation import make_df_testing, update_metafile_for_survey_creation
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

    def test_dotted_filename_does_not_supply_missing_condition(self):
        rows = self.rows.replace({"clip": {"file1.wav": "voice.1.wav", "file10.wav": "voice.2.wav"}})
        missing = (rows["clip"] == "voice.1.wav") & (rows.condition == "anchor")
        with self.assertRaisesRegex(AssertionError, r"File 'voice\.1' is missing 'anchor'"):
            validate_survey_testing_input(rows[~missing], "clip")

    def test_dotted_filenames_keep_their_own_links(self):
        rows = self.rows.replace({"clip": {"file1.wav": "voice.1.wav", "file10.wav": "voice.2.wav"}})
        result = update_metafile_for_survey_creation(rows, rows, "clip")
        for _, row in result.iterrows():
            self.assertEqual(row[row.condition + "_condition_filepath"], row.resource_link)

    def test_metadata_keeps_one_link_per_file_and_condition(self):
        result = make_df_testing(self.rows.condition.unique(), self.rows, "clip")
        columns = ["clip", "condition", "resource_link"]
        self.assertCountEqual(
            result[columns].itertuples(index=False, name=None),
            self.rows[columns].itertuples(index=False, name=None),
        )
