import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import pandas as pd

from survey.survey_preparation import (
    make_df_testing,
    prepare_survey_quotas,
    update_metafile_for_survey_creation,
)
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

    def test_export_matches_each_question_and_choice_to_the_input(self):
        root = Path(__file__).resolve().parent
        recipe = json.loads((root / "examples/mushra_recipe_release.json").read_text())
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            rows = pd.DataFrame(
                [(clip, condition, f"https://example.org/{condition}/{clip}")
                 for clip in ("voice.1.wav", "voice.2.wav", "voice.3.wav", "voice.4.wav")
                 for condition in ("ref", "anchor", "codec")],
                columns=self.rows.columns,
            )
            rows.to_csv(output / "clips.csv", index=False)
            recipe["survey_config"].update(
                testing_metafile=str(output / "clips.csv"),
                target_filename_column="clip",
                output_dir=directory,
            )
            config = output / "recipe.json"
            config.write_text(json.dumps(recipe))
            run = subprocess.run(
                [sys.executable, "create_mushra_test.py", "-ji", str(config)],
                cwd=root, capture_output=True, text=True,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            elements = json.loads(next(output.rglob("*.qsf")).read_text())["SurveyElements"]
            metadata = pd.read_csv(next(output.rglob("meta_survey.csv")))
            questions = {
                item["PrimaryAttribute"]: item["Payload"]["Choices"]
                for item in elements
                if item["Element"] == "SQ" and "https://example.org/" in json.dumps(item)
            }
            self.assertEqual(len(metadata), len(rows))
            self.assertEqual(set(questions), set(metadata["QID"]))
            self.assertEqual(len(questions), rows["clip"].nunique())
            for row in metadata.itertuples():
                choices = questions[row.QID]
                self.assertEqual(len(choices), rows.condition.nunique())
                self.assertIn(row.resource_link, choices[str(int(row.condition_index))]["Display"])

    def test_small_surveys_keep_each_question_once(self):
        for size, blocks in [(5, None), (2, 3)]:
            with self.subTest(size=size, blocks=blocks):
                options = {
                    "seed": 1,
                    "blocks": {"number_of_blocks": blocks, "number_of_questions_per_block": None},
                }
                questions = pd.DataFrame({"clip": range(size)})
                groups = prepare_survey_quotas(questions, options, ["ref", "anchor", "codec"])
                self.assertCountEqual(pd.concat(groups.values())["clip"], range(size))
