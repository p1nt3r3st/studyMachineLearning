from collections.abc import Callable
from functools import wraps
from pathlib import Path


def handle_loading_errors(func: Callable):
    @wraps(func)
    def wrapper(self, path: str | Path, delimiter: str = ";"):
        try:
            df = func(self, path, delimiter)

        except FileNotFoundError as exc:
            self.loading_logger.log_file_not_found_error(exc, path)

        except PermissionError as exc:
            self.loading_logger.log_permission_error(exc, path)

        except ValueError as exc:
            self.loading_logger.log_value_error(exc, path)

        except OSError as exc:
            self.loading_logger.log_os_error(exc, path)

        except Exception as exc:
            self.loading_logger.log_exception_error(exc, path)

        else:
            self.loading_logger.log_success(path)
            return df
            
    return wrapper
