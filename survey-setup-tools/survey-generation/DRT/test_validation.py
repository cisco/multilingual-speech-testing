import tempfile
import unittest
from pathlib import Path

from utils import validation


class MetafileTests(unittest.TestCase):
    def test_documented_columns_without_filepath(self):
        hearing = "filename,target,resource_link\n" + "".join(
            f"{i}.wav,{i:03d},https://example.org/{i}.wav\n" for i in range(6)
        )
        training = (
            "filename,type,target,alternative1,resource_link\n"
            "132.wav,clean,jilt,guilt,https://example.org/132.wav\n"
        )
        testing = (
            "filename,block,target,alternative1,resource_link\n"
            "123.wav,1,myth,miss,https://example.org/123.wav\n"
        )
        cases = (
            (validation.read_hearing_test_metafile, hearing),
            (validation.read_training_metafile, training),
            (validation.read_validation_metafile, testing),
            (validation.read_survey_experiment_input_metafile, testing),
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.csv"
            for reader, contents in cases:
                with self.subTest(reader=reader.__name__):
                    path.write_text(contents, encoding="utf-8")
                    frame = reader(path)
                    self.assertEqual(len(frame), len(contents.splitlines()) - 1)
