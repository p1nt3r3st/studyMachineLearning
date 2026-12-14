from pathlib import Path

import pandas as pd

from studymachinelearning.services.dataFrameSanitizer import DataFrameSanitizer
from studymachinelearning.services.pathManager import PathManager

from .decorators import handle_loading_errors
from .loadingLogger import LoadingLogger


class DataLoader:
    """Загружает данные и удаляет служебные столбцы."""

    def __init__(self) -> None:
        """Подключает сервисы работы с путями, таблицами и журналом."""
        self.path_manager = PathManager()
        self.data_frame_sanitizer = DataFrameSanitizer()
        self.loading_logger = LoadingLogger()

    @handle_loading_errors
    def load_csv(
        self,
        file_path: str | Path,
        delimiter: str = ";",
    ) -> pd.DataFrame:
        """Читает CSV с заданным разделителем."""
        path = self.path_manager.relative_to_root(file_path)
        df = pd.read_csv(path, sep=delimiter)
        return self.data_frame_sanitizer.get_dropped_unnamed_columns_df(df)
