from pathlib import Path

from studymachinelearning.logger.logger import logger
from studymachinelearning.services.pathManager import PathManager

from .loadingError import LoadingError


class LoadingLogger:
    path_manager = PathManager()

    def log_file_not_found_error(self, exc: FileNotFoundError, path: str | Path) -> None:
        logger.error(f"Файл не найден по пути: {path}")
        raise LoadingError(f"Файл не найден: {path}") from exc

    def log_permission_error(self, exc: PermissionError, path: str | Path) -> None:
        logger.error(f"Нет прав доступа к файлу: {path}")
        raise LoadingError(f"Недостаточно прав для чтения: {path}") from exc

    def log_value_error(self, exc: ValueError, path: str | Path) -> None:
        logger.error(f"Ошибка в структуре данных файла {path}: {exc}")
        raise LoadingError(f"Некорректный формат файла: {path}") from exc

    def log_os_error(self, exc: OSError, path: str | Path) -> None:
        logger.error(f"Системная ошибка при чтении {path}: {exc}")
        raise LoadingError(f"Ошибка ввода-вывода: {path}") from exc

    def log_exception_error(self, exc: Exception, path: str | Path) -> None:
        """Сохраняет стек вызовов при непредвиденной ошибке загрузки."""
        logger.exception("Непредвиденная ошибка загрузки файла %s", path)
        raise LoadingError(f"Не удалось загрузить файл: {path}") from exc

    def log_success(self, path: str | Path) -> None:
        """Записывает путь к загруженному файлу относительно рабочего каталога."""
        relative_path = self.path_manager.relative_to_root(path, walk_up=True)
        logger.info("Файл успешно загружен: %s", relative_path)
