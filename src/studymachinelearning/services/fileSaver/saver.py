from collections.abc import Callable
from pathlib import Path

from pandas import DataFrame

from studymachinelearning.services.pathManager import PathManager


class FileSaver:

    def __init__(self) -> None:
            self.path_manager = PathManager()

    
    def _save(
        self,
        input_file_path: Path,
        output_directory: Path,
        output_path_getter: Callable[[Path, Path], Path],
        writer: Callable[..., None],
        **writer_kwargs,
    ) -> Path:
        output_file_path = output_path_getter(
            input_file_path,
            output_directory,
        )

        writer(
            output_file_path,
            **writer_kwargs,
        )

        return output_file_path

    def save_csv(self, df: DataFrame, input_file_path: Path, output_directory: Path) -> Path:
        return self._save(
            input_file_path=input_file_path,
            output_directory=output_directory,
            output_path_getter=self.path_manager.get_output_csv,
            writer=df.to_csv,
            index=False,
            encoding="utf-8-sig",
        )

    def save_xlsx(self, df: DataFrame, input_file_path: Path, output_directory: Path) -> Path:
        return self._save(
            input_file_path=input_file_path,
            output_directory=output_directory,
            output_path_getter=self.path_manager.get_output_xlsx,
            writer=df.to_excel,
            index=False,
        )

    def save_json(self, df: DataFrame, input_file_path: Path, output_directory: Path) -> Path:
        return self._save(
            input_file_path=input_file_path,
            output_directory=output_directory,
            output_path_getter=self.path_manager.get_output_json,
            writer=df.to_json,
            index=False,
        )
