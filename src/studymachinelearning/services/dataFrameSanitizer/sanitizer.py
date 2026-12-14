from pandas import DataFrame


class DataFrameSanitizer:

    def _get_unnamed_columns_to_drop(self, df: DataFrame) -> list[str]:
        return [
            column
            for column in df.columns
            if str(column).startswith("Unnamed")
        ]

    def get_dropped_unnamed_columns_df(self, df: DataFrame) -> DataFrame:
        columns_to_drop = self._get_unnamed_columns_to_drop(df)
        return df.drop(columns=columns_to_drop)