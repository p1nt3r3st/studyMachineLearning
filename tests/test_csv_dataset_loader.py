from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pandas import DataFrame
from pandas.testing import assert_frame_equal

from studymachinelearning.services.csv_dataset_loader import CsvDatasetLoader
from studymachinelearning.services.csvDatasetLoader import CsvDatasetLoader as PackageLoader
from studymachinelearning.services.dataLoader import LoadingError


class TestCsvDatasetLoader(TestCase):
    """Проверяет загрузку CSV через публичный метод сервиса."""

    def setUp(self) -> None:
        """Готовит отдельный путь для каждого теста."""
        directory = self.enterContext(TemporaryDirectory())
        self.path = Path(directory) / "dataset.csv"
        self.loader = CsvDatasetLoader()

    def test_import_paths(self) -> None:
        """Оба пути импорта предоставляют один класс загрузчика."""
        self.assertIs(CsvDatasetLoader, PackageLoader)

    def test_load_comma_separated_file(self) -> None:
        """По умолчанию читает CSV с запятой по абсолютному пути."""
        self.path.write_text("age,region\n25,north\n", encoding="utf-8")

        with self.assertLogs("studymachinelearning") as logs:
            dataset = self.loader.load(path=self.path)

        assert_frame_equal(dataset, DataFrame({"age": [25], "region": ["north"]}))
        self.assertEqual(len(logs.records), 1)
        self.assertIn(self.path.name, logs.output[0])

    def test_load_with_custom_delimiter(self) -> None:
        """Читает относительный путь и удаляет служебный индекс из CSV."""
        self.path.write_text(";age;region\n0;25;north\n", encoding="utf-8")

        with chdir(self.path.parent), self.assertLogs("studymachinelearning"):
            dataset = self.loader.load(self.path.name, delimiter=";")

        assert_frame_equal(dataset, DataFrame({"age": [25], "region": ["north"]}))

    def test_missing_file(self) -> None:
        """Сохраняет причину ошибки при отсутствии файла."""
        with (
            self.assertLogs("studymachinelearning", level="ERROR") as logs,
            self.assertRaises(LoadingError) as error,
        ):
            self.loader.load(self.path)

        self.assertIsInstance(error.exception.__cause__, FileNotFoundError)
        self.assertEqual(len(logs.records), 1)

    def test_read_errors(self) -> None:
        """Каждый обработчик сохраняет исходную ошибку чтения."""
        for cause in (PermissionError(), ValueError(), OSError(), RuntimeError()):
            with self.subTest(cause=cause):
                with (
                    patch("pandas.read_csv", side_effect=cause),
                    self.assertLogs("studymachinelearning", level="ERROR") as logs,
                    self.assertRaises(LoadingError) as error,
                ):
                    self.loader.load(self.path)

                self.assertIs(error.exception.__cause__, cause)
                self.assertEqual(len(logs.records), 1)
