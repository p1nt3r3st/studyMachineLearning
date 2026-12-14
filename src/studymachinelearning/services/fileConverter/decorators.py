from collections.abc import Callable
from functools import wraps
from pathlib import Path


def handle_conversion_errors(func: Callable):
    @wraps(func)
    def wrapper(self, input_file_path: str | Path, output_directory: str | Path | None = None):
        try:
            output_file_path = func(self, input_file_path, output_directory)

        except FileNotFoundError as exc:
            self.conversion_logger.log_file_not_found_error(exc, input_file_path)

        except PermissionError as exc:
            self.conversion_logger.log_permission_error(exc, input_file_path)

        except ValueError as exc:
            self.conversion_logger.log_value_error(exc, input_file_path)

        except OSError as exc:
            self.conversion_logger.log_os_error(exc, input_file_path)

        except Exception as exc:
            self.conversion_logger.log_exception_error(exc)

        else:
            self.conversion_logger.log_successfully_save(input_file_path, output_file_path)
    return wrapper