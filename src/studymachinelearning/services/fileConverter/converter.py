from collections.abc import Callable
from pathlib import Path

import pandas as pd

from studymachinelearning.services.dataFrameSanitizer import DataFrameSanitizer
from studymachinelearning.services.fileSaver import FileSaver
from studymachinelearning.services.pathManager import PathManager

from .conversionLogger import ConversionLogger
from .decorators import handle_conversion_errors


class FileConverter:

    def __init__(self) -> None:
        self.path_manager = PathManager()
        self.conversion_logger = ConversionLogger()
        self.data_frame_sanitizer = DataFrameSanitizer()
        self.file_saver = FileSaver()

    def _convert(
        self,
        input_file_path: str | Path,
        output_directory: str | Path | None,
        reader: Callable[..., pd.DataFrame],
        saver: Callable[..., Path],
        **reader_kwargs,
    ) -> Path:
        input_file_path = self.path_manager.relative_to_root(input_file_path)
        output_directory = self.path_manager.relative_to_root(output_directory)

        df = reader(input_file_path, **reader_kwargs)
        df = self.data_frame_sanitizer.get_dropped_unnamed_columns_df(df)

        return saver(df, input_file_path, output_directory)

    def _convert_from_xlsx_to_csv(
        self,
        input_file_path: str | Path,
        output_directory: str | Path | None = None,
    ) -> Path:
        return self._convert(
            input_file_path=input_file_path,
            output_directory=output_directory,
            reader=pd.read_excel,
            saver=self.file_saver.save_csv,
        )

    def _convert_from_json_to_csv(
        self,
        input_file_path: str | Path,
        output_directory: str | Path | None = None,
    ) -> Path:
        return self._convert(
            input_file_path=input_file_path,
            output_directory=output_directory,
            reader=pd.read_json,
            saver=self.file_saver.save_csv,
        )

    def _convert_from_csv_to_xlsx(
        self,
        input_file_path: str | Path,
        output_directory: str | Path | None = None,
        delimiter: str = ";",
    ) -> Path:
        return self._convert(
            input_file_path=input_file_path,
            output_directory=output_directory,
            reader=pd.read_csv,
            saver=self.file_saver.save_xlsx,
            delimiter=delimiter,
        )

    def _convert_from_csv_to_json(
        self,
        input_file_path: str | Path,
        output_directory: str | Path | None = None,
        delimiter: str = ";",
    ) -> Path:
        return self._convert(
            input_file_path=input_file_path,
            output_directory=output_directory,
            reader=pd.read_csv,
            saver=self.file_saver.save_json,
            delimiter=delimiter,
        )

    @handle_conversion_errors
    def xlsx_to_csv(self, input_file_path: str | Path, output_directory: str | Path | None = None):
        return self._convert_from_xlsx_to_csv(input_file_path, output_directory)

    @handle_conversion_errors
    def csv_to_xlsx(self, input_file_path: str | Path, output_directory: str | Path | None = None, delimiter: str = ";"):
        return self._convert_from_csv_to_xlsx(input_file_path, output_directory, delimiter)

    @handle_conversion_errors
    def json_to_csv(self, input_file_path: str | Path, output_directory: str | Path | None = None):
        return self._convert_from_json_to_csv(input_file_path, output_directory)

    @handle_conversion_errors
    def csv_to_json(self, input_file_path: str | Path, output_directory: str | Path | None = None, delimiter: str = ";"):
        return self._convert_from_csv_to_json(input_file_path, output_directory, delimiter)
