"""myTableSQLDerivateCreditWatchList.py."""

__title__: str = "myTableSQLDerivateCreditWatchList"
__version__: str = "0.1.1"
__author__: str = "Oliver Rudow"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

import dataclasses
import sqlite3
from typing import Optional
from mydatabase import mySQLDataBase, myTableSQL
from myauxiliary import myAuxiliary
from mysharesdefinition import myDerivateWatchListDefinitions


@dataclasses.dataclass(init=False)
class MyTableSQLDerivateCreditWatchList(myTableSQL.MyTableSQL):
    """
        Class for providing variables and functions to manage the Web Shop List.
        The Class is based on SQLite3.
    """

    _str_derivate_watch_list_name: str = dataclasses.field(repr=False, default='')

    _dict_table_settings: dict[str, tuple] = dataclasses.field(repr=False, default=dict[str, tuple])

    # column indices
    _int_derivate_watch_list_quote_isin_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_percent_of_float_credit_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_ratio_credit_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_percent_change_credit_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_date_delta_this_month_credit_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_absolute_score_eval_column_index: int = dataclasses.field(repr=False, default=0)

    # column names
    _str_derivate_watch_list_quote_isin_column_name: str = dataclasses.field(repr=False, default='')
    _str_derivate_watch_list_short_percent_of_float_credit_column_name: str = dataclasses.field(repr=False, default='')
    _str_derivate_watch_list_short_ratio_credit_column_name: str = dataclasses.field(repr=False, default='')
    _str_derivate_watch_list_short_percent_change_credit_column_name: str = dataclasses.field(repr=False, default='')
    _str_derivate_watch_list_short_date_delta_this_month_credit_column_name: str = dataclasses.field(repr=False, default='')
    _str_derivate_watch_list_absolute_score_eval_column_name: str = dataclasses.field(repr=False, default='')

    # value
    _str_derivate_watch_list_quote_isin_value: str = dataclasses.field(repr=False, default='')
    _int_derivate_watch_list_short_percent_of_float_credit_value: int |str = dataclasses.field(repr=False, default='')
    _int_derivate_watch_list_short_ratio_credit_value: int | str = dataclasses.field(repr=False, default='')
    _int_derivate_watch_list_short_percent_change_credit_value: int | str = dataclasses.field(repr=False, default='')
    _int_derivate_watch_list_short_date_delta_this_month_credit_value: int | str = dataclasses.field(repr=False, default='')
    _float_derivate_watch_list_absolute_score_eval_value: float | str = dataclasses.field(repr=False, default='')

    # source column names
    _str_source_table_name: str = dataclasses.field(repr=False, default='')
    _str_source_quote_isin_column_name: str = dataclasses.field(repr=False, default='')
    _str_source_short_percent_of_float_column_name: str = dataclasses.field(repr=False, default='')
    _str_source_short_ratio_column_name: str = dataclasses.field(repr=False, default='')
    _str_source_short_percent_change_column_name: str = dataclasses.field(repr=False, default='')
    _str_source_short_date_delta_this_month: str = dataclasses.field(repr=False, default='')

    # score table
    _str_score_table_name: str = dataclasses.field(repr=False, default='')
    _str_score_table_credit_points_column_name: str = dataclasses.field(repr=False, default='')
    _str_score_table_min_threshold_column_name: str = dataclasses.field(repr=False, default='')

    # Variables for use with SQLite3
    _str_insert_string: str = dataclasses.field(repr=False, default='')

    _list_entire_row: list = dataclasses.field(repr=False, default=list)

    def __init__(self, the_sql_connection: sqlite3.Connection,
                 the_sql_cursor: sqlite3.Cursor) -> None:
        super().__init__(the_sql_connection, the_sql_cursor)

        self._dict_table_settings = {}

        # SQL Data Base Scheme
        self.set_sql_data_base_schema(myDerivateWatchListDefinitions.STR_DATA_BASE_SCHEMA_NAME)

        # SQL Table Name
        self.set_flag_add_date_2_table_name(myDerivateWatchListDefinitions.DATA_BASE_FLAG_ADD_DATE)
        self.set_table_name(myDerivateWatchListDefinitions.STR_DATA_BASE_TABLE_EVAL_NAME)

        # delete preceding tables
        self.set_flag_clean_preceded_tables(myDerivateWatchListDefinitions.DATA_BASE_FLAG_CLEAN_PRECEDED_DATA)
        self.set_number_preceded_tables(myDerivateWatchListDefinitions.DATA_BASE_INT_NUMBER_PRECEDED_DATA)

        if self._flag_clean_preceded_tables:
            self.clean_preceded_tables(self._str_table_name)

        # add date to table name
        if self._flag_add_date_2_file_name:
            self.set_table_name(myAuxiliary.add_date_2_object_name(self.get_table_name, 'tailing'))

        # column quote isin
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_QUOTE_ISIN

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # column short percent of float
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_OF_FLOAT

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # column short ratio credit
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_RATIO

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # column short percent change
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_CHANGE

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # columns short date delta this month
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_DATE_DELTA_THIS_MONTH

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # column absolute eval
        my_special_tuple = myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_ABSOLUTE_SCORE

        self._dict_table_settings[my_special_tuple[self._index_tuple.OPTION_NAME]] = (
            my_special_tuple)[self._index_tuple.DATA_CONTENT]

        # SQL Data Base Column Settings
        self.set_dict_table_settings(self._dict_table_settings)

        # check static watch list exists
        self._str_some_table_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_QUOTE_ISIN)

        self.drop_sql_table()

        self._bool_sql_data_base_table = (self.check_sql_data_base_table_exists() and
                                      self.check_sql_data_base_table_column_name(self._str_some_table_column_name) and
                                      self.check_sql_data_base_table_is_not_empty())

        self._init_derivate_watch_list_eval_columns()

        if not self._bool_sql_data_base_table:

            self.create_sql_data_base_table()

        self._init_source_table()

        self._init_score_table()

    def _init_derivate_watch_list_eval_columns(self) -> None:

        self._str_derivate_watch_list_quote_isin_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_QUOTE_ISIN)

        self._int_derivate_watch_list_quote_isin_column_index = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_QUOTE_ISIN)

        self._str_derivate_watch_list_short_percent_of_float_credit_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_OF_FLOAT)

        self._int_derivate_watch_list_short_percent_of_float_credit_column_index = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_OF_FLOAT)

        self._str_derivate_watch_list_short_ratio_credit_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_RATIO)

        self._int_derivate_watch_list_short_ratio_credit_column_index = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_RATIO)

        self._str_derivate_watch_list_short_percent_change_credit_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_CHANGE)

        self._int_derivate_watch_list_short_percent_change_credit_value = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_PERCENT_CHANGE)

        self._str_derivate_watch_list_short_date_delta_this_month_credit_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_DATE_DELTA_THIS_MONTH)

        self._int_derivate_watch_list_short_date_delta_this_month_credit_column_index = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_SHORT_DATE_DELTA_THIS_MONTH)

        self._str_derivate_watch_list_absolute_score_eval_column_name = self.get_column_name_from_dict(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_ABSOLUTE_SCORE)

        self._int_derivate_watch_list_absolute_score_eval_column_index = self.get_column_index_from_list(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_EVAL_ABSOLUTE_SCORE)

    def _init_source_table(self) -> None:
        self._str_source_table_name = myDerivateWatchListDefinitions.STR_DATA_BASE_TABLE_NAME

        self._str_source_quote_isin_column_name = (
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_QUOTE_ISIN[self._index_tuple.DATA_CONTENT][0])

        self._str_source_short_percent_of_float_column_name = (
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_PERCENT_OF_FLOAT[
                self._index_tuple.DATA_CONTENT][0])

        self._str_source_short_ratio_column_name = (
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_RATIO[self._index_tuple.DATA_CONTENT][0])

        self._str_source_short_percent_change_column_name = (
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_PERCENT_CHANGE[
                self._index_tuple.DATA_CONTENT][0])

        self._str_source_short_date_delta_this_month = (
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_DATE_DELTA_THIS_MONTH[
                self._index_tuple.DATA_CONTENT][0])


        #TODO check table and columns are existing

    def _init_score_table(self) -> None:

        self._str_score_table_name = myDerivateWatchListDefinitions.STR_SCORE_TABLE_NAME

        self._str_score_table_min_threshold_column_name = (
            myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_MIN_THRESHOLD)[
                                        self._index_tuple.DATA_CONTENT][0]

        self._str_score_table_credit_points_column_name = (
            myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_CREDIT_POINTS)[
                                        self._index_tuple.DATA_CONTENT][0]

    def get_derivate_watch_list_eval_quote_isin_column_name(self) -> str:

        return self._str_derivate_watch_list_quote_isin_column_name

    def _get_data_from_derivate_watch_list(self) -> None:

        str_table_definition: str = f'{self._str_derivate_watch_list_quote_isin_column_name}'

        str_text = (f'INSERT INTO {self._str_sql_schema}.{self._str_table_name}'
                    f'({str_table_definition}) '
                    f'SELECT {self._str_source_quote_isin_column_name} '
                    f'FROM {myDerivateWatchListDefinitions.STR_DATA_BASE_TABLE_NAME}')

        try:

            self._my_sql_cursor.execute(str_text)

            self._my_sql_connection.commit()

        except sqlite3.OperationalError as err:

            print(f'---- Operational Error in {__title__}, {self._get_data_from_derivate_watch_list.__name__} ----, \n'
                  f'---- the Text {str_text} has caused an Error {err} ! ----')

            exit(1)

    def _set_score_table(self, list_score_table_data: list[tuple],
                         set_first_column: Optional[set] = None,
                         set_second_column: Optional[set] = None) -> None:

        self.drop_sql_table(myDerivateWatchListDefinitions.STR_SCORE_TABLE_NAME)

        _first_column = ()

        if set_first_column is None:

            _first_column = myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_MIN_THRESHOLD[
                                        self._index_tuple.DATA_CONTENT]

        else:

            _first_column = set_first_column

        _second_column = ()

        if set_second_column is None:

            _second_column = myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_CREDIT_POINTS[
                self._index_tuple.DATA_CONTENT]

        else:

            _second_column = set_second_column

        my_list: list = [' '.join(_first_column), ' '.join(_second_column)]

        str_table_definition = ', '.join(my_list)


        str_text = (f'CREATE TABLE IF NOT EXISTS {myDerivateWatchListDefinitions.STR_SCORE_TABLE_NAME} '
                    f'({str_table_definition})')

        str_text_insert = f'INSERT INTO {myDerivateWatchListDefinitions.STR_SCORE_TABLE_NAME} VALUES (?, ?) '

        try:

            self._my_sql_cursor.execute(str_text)

            self._my_sql_cursor.executemany(str_text_insert, list_score_table_data)

            self._my_sql_connection.commit()

        except sqlite3.OperationalError as err:

            print(f'---- Operational Error in {__title__}, {self._set_score_table.__name__} ----, \n'
                  f'---- the Text {str_text} has caused an Error {err} ! ----')

            exit(1)

    def _eval_short_percent_of_float_credit(self) -> None:

        # generate score table
        self._set_score_table(myDerivateWatchListDefinitions.LIST_SHORT_PERCENT_OF_FLOAT_CREDIT_TABLE)

        str_target_column = self._str_derivate_watch_list_short_percent_of_float_credit_column_name
        str_source_column = self._str_source_short_percent_of_float_column_name

        self._evaluate_parameter_credit_through_score_table(str_target_column, str_source_column)

    def _eval_short_range_credit(self) -> None:

        # generate score table
        self._set_score_table(myDerivateWatchListDefinitions.LIST_SHORT_RATIO_CREDIT_TABLE)

        str_target_column = self._str_derivate_watch_list_short_ratio_credit_column_name
        str_source_column = self._str_source_short_ratio_column_name

        self._evaluate_parameter_credit_through_score_table(str_target_column, str_source_column)

    def _eval_short_range_change_credit(self) -> None:

        # generate score table
        self._set_score_table(myDerivateWatchListDefinitions.LIST_SHORT_CHANGE_CREDIT_TABLE)

        str_target_column = self._str_derivate_watch_list_short_percent_change_credit_column_name
        str_source_column = self._str_source_short_percent_change_column_name

        self._evaluate_parameter_credit_through_score_table(str_target_column, str_source_column)

    def _eval_short_date_delta_this_month_credit(self) -> None:

        # generate score table
        self._set_score_table(myDerivateWatchListDefinitions.LIST_SHORT_DATE_DELTA_THIS_MONTH_CREDIT_TABLE)

        str_target_column = self._str_derivate_watch_list_short_date_delta_this_month_credit_column_name
        str_source_column = self._str_source_short_date_delta_this_month

        self._evaluate_parameter_credit_through_score_table(str_target_column, str_source_column)

    def _evaluate_parameter_credit_through_score_table(self, str_target_column: str, str_source_column: str) -> None:

        str_target = self._str_table_name
        str_source = self._str_source_table_name

        str_score = self._str_score_table_name
        str_score_th = self._str_score_table_min_threshold_column_name
        str_score_credit = self._str_score_table_credit_points_column_name

        str_target_id = self._str_derivate_watch_list_quote_isin_column_name
        str_source_id = self._str_derivate_watch_list_quote_isin_column_name

        str_target_col = str_target_column
        str_source_col = str_source_column

        str_text = (f'UPDATE {str_target} AS target '
                    f'SET {str_target_col} = ('
                    f'SELECT cfg.{str_score_credit} '
                    f'FROM {str_score} AS cfg '
                    f'INNER JOIN {str_source} AS src ON target.{str_target_id} = src.{str_source_id} '
                    f'WHERE src.{str_source_col} >= cfg.{str_score_th} '
                    f'AND src.{str_source_col} IS NOT NULL '
                    f'AND src.{str_source_col} != "" '
                    f'ORDER BY cfg.{str_score_th} DESC '
                    f'LIMIT 1 '
                    f') '
                    f'WHERE EXISTS ('
                    f' SELECT 1 FROM {str_source} AS src '
                    f'  WHERE src.{str_source_id} = target.{str_target_id} '
                    f'    AND src.{str_source_col} IS NOT NULL '
                    f'    AND src.{str_source_col} != "")')

        try:

            self._my_sql_cursor.execute(str_text)

            self._my_sql_connection.commit()

        except sqlite3.OperationalError as err:

            print(f'---- Operational Error in {__title__}, '
                  f'{self._evaluate_parameter_credit_through_score_table.__name__} ----, \n'
                  f'---- the Text {str_text} has caused an Error {err} ! ----')

            exit(1)

    def _evaluate_absolute_score_credit(self) -> None:

        self._set_score_table(myDerivateWatchListDefinitions.LIST_WEIGHT_SCORE_TABLE,
                              myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_WEIGHT_NAME[
                self._index_tuple.DATA_CONTENT],
                              myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_WEIGHT[
                                  self._index_tuple.DATA_CONTENT]
                              )

        _score = self._str_score_table_name

        _score_first_col = myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_WEIGHT_NAME[
            self._index_tuple.DATA_CONTENT][0]

        _score_second_col = myDerivateWatchListDefinitions.TUPLE_SCORE_TABLE_WEIGHT[
            self._index_tuple.DATA_CONTENT][0]

        _table = self._str_table_name

        _result = self._str_derivate_watch_list_absolute_score_eval_column_name

        value_1 = self._str_derivate_watch_list_short_percent_of_float_credit_column_name

        value_2 = self._str_derivate_watch_list_short_ratio_credit_column_name

        value_3 = self._str_derivate_watch_list_short_percent_change_credit_column_name

        value_4 = self._str_derivate_watch_list_short_date_delta_this_month_credit_column_name

        str_text = (f'UPDATE {_table} '
                    f'SET {_result} = ROUND(CAST('  # Start der Rundung
                    f'('
                    f'COALESCE({value_1} * s.w_1, 0) + '
                    f'COALESCE({value_2} * s.w_2, 0) + '
                    f'COALESCE({value_3} * s.w_3, 0) + '
                    f'COALESCE({value_4} * s.w_4, 0)) AS REAL '
                    f') '
                    f'/ '
                    f'CAST('  # Sicherstellen, dass der Nenner als Zahl gewertet wird
                    f'(CASE WHEN {value_1} IS NOT NULL THEN s.w_1 ELSE 0 END) + '
                    f'(CASE WHEN {value_2} IS NOT NULL THEN s.w_2 ELSE 0 END) + '
                    f'(CASE WHEN {value_3} IS NOT NULL THEN s.w_3 ELSE 0 END) + '
                    f'(CASE WHEN {value_4} IS NOT NULL THEN s.w_4 ELSE 0 END) '
                    f'AS REAL), 1) '  # Ende der Rundung auf 1 Nachkommastelle
                    f'FROM '
                    f'( '
                    f'SELECT '
                    f'( SELECT {_score_second_col} FROM {_score} WHERE {_score_first_col} = \'weight_1\' ) AS w_1, '
                    f'( SELECT {_score_second_col} FROM {_score} WHERE {_score_first_col} = \'weight_2\' ) AS w_2, '
                    f'( SELECT {_score_second_col} FROM {_score} WHERE {_score_first_col} = \'weight_3\' ) AS w_3, '
                    f'( SELECT {_score_second_col} FROM {_score} WHERE {_score_first_col} = \'weight_4\' ) AS w_4 '
                    f') '
                    f'AS s '
                    f'WHERE ('
                    f'{value_1} IS NOT NULL OR '
                    f'{value_2} IS NOT NULL OR '
                    f'{value_3} IS NOT NULL OR '
                    f'{value_4} IS NOT NULL '
                    f')')

        try:

            self._my_sql_cursor.execute(str_text)

            self._my_sql_connection.commit()

        except sqlite3.OperationalError as err:

            print(f'---- Operational Error in {__title__}, {self._evaluate_absolute_score_credit.__name__} ----, \n'
                  f'---- the Text {str_text} has caused an Error {err} ! ----')

            exit(1)

    def evaluate_derivate_credits(self) -> None:

        self._get_data_from_derivate_watch_list()

        self._eval_short_percent_of_float_credit()

        self._eval_short_range_credit()

        self._eval_short_range_change_credit()

        self._eval_short_date_delta_this_month_credit()

        self._evaluate_absolute_score_credit()

if __name__ == "__main__":
    mySQLDB = mySQLDataBase.MySQLDataBase()
