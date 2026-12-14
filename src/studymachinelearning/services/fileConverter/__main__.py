from pathlib import Path

from .converter import FileConverter

dir_path = Path.cwd()
data_path = dir_path / "src" / "neuralnetworkprojectforherniasurgeries" / "application" / "dataset" / "excel"
excel_path = data_path / "все таблицы.xlsx"
directory_name = data_path.parent / "csv"

conversion_handler = FileConverter()
conversion_handler.xlsx_to_csv(input_file_path=excel_path, output_directory=directory_name)