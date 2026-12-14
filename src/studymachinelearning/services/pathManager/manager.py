from collections.abc import Callable
from pathlib import Path


class PathManager:

    def __init__(self,):
         pass

    def _suffix_to_csv(self, path: Path) -> Path:
        csv_suffix = ".csv"
        return path.with_suffix(csv_suffix)

    def _suffix_to_xlsx(self, path: Path) -> Path:
        csv_xlsx = ".xlsx"
        return path.with_suffix(csv_xlsx)

    def _suffix_to_json(self, path: Path) -> Path:
        csv_xlsx = ".json"
        return path.with_suffix(csv_xlsx)

        
    def _resolve_base_path(self, input_file_path: str | Path, output_directory: str | Path | None = None) -> Path:
        if output_directory:
            return Path(output_directory) / Path(input_file_path).name
        else:
            return Path(input_file_path)\

    def _str_to_pathlib(self, path: str | Path | None) -> Path:
        if path:
            return Path(path)
        else:
            return Path()


    def _get_output_path(self, input_file_path: Path, output_directory: Path, suffix_changer: Callable[[Path], Path]) -> Path:
        base_path = self._resolve_base_path(input_file_path, output_directory)
        return suffix_changer(base_path)

    def relative_to_root(
        self,
        path: str | Path | None,
        *,
        walk_up: bool = False,
    ) -> Path:
        """Строит путь от рабочего каталога, при walk_up разрешает переходы через «..»."""
        root = Path.cwd()
        path = self._str_to_pathlib(path)
        return path.resolve().relative_to(root, walk_up=walk_up)

        
    def get_output_csv(self, input_file_path: Path, output_directory: Path) -> Path:
        return self._get_output_path(
            input_file_path=input_file_path,
            output_directory=output_directory,
            suffix_changer=self._suffix_to_csv,
        )

    def get_output_xlsx(self, input_file_path: Path, output_directory: Path) -> Path:
        return self._get_output_path(
            input_file_path=input_file_path,
            output_directory=output_directory,
            suffix_changer=self._suffix_to_xlsx,
        )

    def get_output_json(self, input_file_path: Path, output_directory: Path) -> Path:
        return self._get_output_path(
            input_file_path=input_file_path,
            output_directory=output_directory,
            suffix_changer=self._suffix_to_json,
        )
