from pathlib import Path

from studymachinelearning.services.pathManager.manager import (
    PathManager,
)
from studymachinelearning.logger.logger import logger

from .conversionError import ConversionError


class ConversionLogger:

    path_manager = PathManager()

    def log_file_not_found_error(self, exc: FileNotFoundError, input_file_path: str | Path) -> None:
        logger.exception(f"Файл не найден: {input_file_path}")
        raise ConversionError(
            f"Не найден файл: {input_file_path}"
        ) from exc

    def log_permission_error(self, exc: PermissionError, input_file_path: str | Path) -> None:
        logger.exception(f"Нет доступа к файлу: {input_file_path}")
        raise ConversionError(
            f"Недостаточно прав для работы с файлом: {input_file_path}"
        ) from exc

    def log_value_error(self, exc: ValueError, input_file_path: str | Path) -> None:
        logger.exception(f"Некорректный файл: {input_file_path}: {exc}")
        raise ConversionError(
            f"Не удалось прочитать файл: {input_file_path}"
        ) from exc

    def log_os_error(self, exc: OSError, input_file_path: str | Path) -> None:
        logger.exception(f"Ошибка файловой системы: {exc}")
        raise ConversionError(
            f"Ошибка ввода-вывода при обработке {input_file_path}"
        ) from exc

    def log_exception_error(self, exc: Exception) -> None:
        logger.exception(f"Ошибка при конвертации: {exc}")
        raise ConversionError(
            f"Ошибка при конвертации: {exc}"
        ) from exc

    def log_successfully_save(self, input_file_path: str | Path, output_file_path: Path) -> None:
        logger.info(f"Успешно сохранено:\n{self.path_manager.relative_to_root(input_file_path)} -> {self.path_manager.relative_to_root(output_file_path)}")
