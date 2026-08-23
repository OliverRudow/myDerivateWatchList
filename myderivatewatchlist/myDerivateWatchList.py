"""myDerivateWatchList.py."""

__title__: str = "myDerivateWatchList"
__version__: str = "0.1.1"
__author__: str = "Oliver Rudow"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

import dataclasses
from typing import Optional
from mytuple import myTuple
from mydatabase import mySQLDataBase
from myfilebase import myFileBase
from mysharesdefinition import myDerivateWatchListDefinitions
from myderivatewatchlist import myTableSQLDerivateWatchList, myTableSQLDerivateCreditWatchList
from myyfinance import myYFinance


@dataclasses.dataclass(init=False)
class MyDerivateWatchList(mySQLDataBase.MySQLDataBase):
    """

    """
    # Tuple Definition
    _index_tuple: myTuple.MyTuple = dataclasses.field(repr=False, default_factory=type(myTuple.MyTuple))

    # FileBase
    _my_file: myFileBase.MyFileBase = dataclasses.field(repr=False, default_factory=type(myFileBase.MyFileBase))

    # YFinance
    _my_y_finance: myYFinance.MyYFinance = dataclasses.field(repr=False, default_factory=type(myYFinance.MyYFinance))

    # SQL Table Derivate Watch List
    _my_table_sql_derivate_watch_list: myTableSQLDerivateWatchList.MyTableSQLDerivateWatchList = (
        dataclasses.field(repr=False, default_factory=type(myTableSQLDerivateWatchList.MyTableSQLDerivateWatchList)))

    # SQL Table Derivate Credit Watch List
    _my_table_sql_derivate_credit_watch_list: myTableSQLDerivateCreditWatchList.MyTableSQLDerivateCreditWatchList = (
        dataclasses.field(repr=False, default_factory=type(myTableSQLDerivateCreditWatchList.MyTableSQLDerivateCreditWatchList)))

    # tuple indices
    _int_derivate_watch_list_quote_isin_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_shares_short_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_float_shares_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_percent_of_float_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_shares_outstanding_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_ratio_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_shares_short_prior_month_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_percent_change_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_shares_short_previous_month_date_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_date_short_interest_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_date_delta_last_month_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_short_date_delta_this_month_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_held_percent_insiders_column_index: int = dataclasses.field(repr=False, default=0)
    _int_derivate_watch_list_held_percent_institutions_column_index: int = dataclasses.field(repr=False, default=0)

    # table data as list of dict from SQL Data Base
    _list_table_data: list = dataclasses.field(repr=False, default_factory=list)

    _int_actual_quote_index: int = dataclasses.field(repr=False, default=0)

    _int_max_quote_index: int = dataclasses.field(repr=False, default=0)

    _str_actual_quote_isin: str = dataclasses.field(repr=False, default='')

    _list_column_names: list = dataclasses.field(repr=False, default_factory=list)

    _int_num_columns: int = dataclasses.field(repr=False, default=0)

    def __init__(self, y_finance: Optional[myYFinance.MyYFinance] = None,
                 str_working_directory: Optional[str] = None,
                 str_data_base_filename: Optional[str] = None) -> None:
        super().__init__()

        # init myTuple
        self._index_tuple = myTuple.MyTuple

        # init FileBase w/o Config
        self._my_file = myFileBase.MyFileBase()

        # init y_finance
        if y_finance is not None:

            # write modus
            self._my_y_finance = y_finance

        else:

            # read only modus
            self._my_y_finance = None

            # in read only mode the scan flag shall almost be False
            self._flag_scan_watch_list = False

        # init working directory for Data Base
        if str_working_directory is not None:

            self._my_file.set_directory(str_working_directory)

        else:

            self._my_file.set_directory(myDerivateWatchListDefinitions.STR_DATA_BASE_DIR_NAME)

        # init data base filename
        if str_data_base_filename is not None:

            self._my_file.set_file_name(str_data_base_filename)

        else:

            self._my_file.set_file_name(myDerivateWatchListDefinitions.STR_DATA_BASE_FILE_NAME)

        self._list_column_names = []

        # SQL Data Base Name
        self.set_sql_data_base_name(self._my_file.get_entire_file_name)

        # SQL Data Base Connection Settings
        self.set_sql_connection_timeout(myDerivateWatchListDefinitions.DATA_BASE_TIMEOUT)

        self.set_sql_connection_uri(myDerivateWatchListDefinitions.DATA_BASE_CONNECTION_URI)

        # Open SQL DataBase
        self.open_sql_data_base()

        self. _my_table_sql_derivate_watch_list = myTableSQLDerivateWatchList.MyTableSQLDerivateWatchList(
            self._my_sql_connection,
            self._my_sql_cursor)

        self._my_table_sql_derivate_credit_watch_list = myTableSQLDerivateCreditWatchList.MyTableSQLDerivateCreditWatchList(
            self._my_sql_connection,
            self._my_sql_cursor)

        self._list_column_names = self. _my_table_sql_derivate_watch_list.get_column_names()

        if self._list_column_names.__len__() == 0:

            self._list_column_names = myDerivateWatchListDefinitions.LIST_DERIVATE_WATCH_LIST_COLUMN_NAMES

        elif self._list_column_names.__len__() < len(
                myDerivateWatchListDefinitions.LIST_DERIVATE_WATCH_LIST_COLUMN_NAMES):

            self._list_column_names = myDerivateWatchListDefinitions.LIST_DERIVATE_WATCH_LIST_COLUMN_NAMES

        self._int_num_columns = self._list_column_names.__len__()

        self._init_watch_list_column_indices()


    def _get_table_data(self) -> None:

        self._list_table_data = self._my_table_sql_derivate_watch_list.get_table_all_data_as_list_of_dicts()

        self._int_max_quote_index = self._list_table_data.__len__()

    def _init_watch_list_column_indices(self) -> None:

        self._int_derivate_watch_list_quote_isin_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_QUOTE_ISIN[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_prev_shares_short_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHARES_SHORT[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_float_shares_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_FLOAT_SHARES[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_short_percent_of_float_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_PERCENT_OF_FLOAT[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_shares_outstanding_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHARES_OUTSTANDING[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_short_ratio_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_RATIO[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_shares_short_prior_month_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHARES_SHORT_PRIOR_MONTH[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_short_percent_change_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_PERCENT_CHANGE[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_shares_short_previous_month_date_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHARES_SHORT_PREVIOUS_MONTH_DATE[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_data_short_interest_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_DATE_SHORT_INTEREST[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_short_date_delta_last_month_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_DATE_DELTA_LAST_MONTH[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_short_date_delta_this_month_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_SHORT_DATE_DELTA_THIS_MONTH[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_held_percent_insiders_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_HELD_PERCENT_INSIDERS[
                self._index_tuple.OPTION_NAME])

        self._int_derivate_watch_list_held_percent_institutions_column_index = self._list_column_names.index(
            myDerivateWatchListDefinitions.TUPLE_DERIVATE_WATCH_LIST_HELD_PERCENT_INSTITUTIONS[
                self._index_tuple.OPTION_NAME])

    def reset_derivate_watch_list(self) -> None:

        self._my_table_sql_derivate_watch_list.drop_sql_table()

        self._my_table_sql_derivate_watch_list.create_sql_data_base_table()

    def get_table_data(self) -> list:

        return self._list_table_data

    def get_table_column_names(self) -> list:

        return self._list_column_names

    def del_quote(self, str_isin_number: str) -> None:

        self._my_table_sql_derivate_watch_list.del_sql_table_derivate_watch_list_single_quote(str_isin_number)

    def get_num_quotes_in_watch_list(self) -> int:

        return self._my_table_sql_derivate_watch_list.get_table_number_rows()

    def set_derivate_data_of_quote(self, str_quote_isin: str) -> None:

        self._my_y_finance.set_actual_quote_isin(str_quote_isin)

        self._my_y_finance.get_actual_quote_ticker_data_from_y_finance()

        self._my_table_sql_derivate_watch_list.set_sql_table_derivate_watch_list_entire_row(
            self._my_y_finance.get_actual_quote_dict_derivate_watch_list_data)

    def get_derivate_data_of_quote(self) -> None:

        self._my_table_sql_derivate_watch_list.set_sql_table_derivate_watch_list_entire_row(
            self._my_y_finance.get_actual_quote_dict_derivate_watch_list_data)

    def check_quote_in_watch_list(self, str_isin_number: str) -> bool:

        return self._my_table_sql_derivate_watch_list.check_sql_table_derivate_watch_list_is_quote_per_isin(
            str_isin_number)

    def evaluate_derivate_credits(self) -> None:

        self._my_table_sql_derivate_credit_watch_list.evaluate_derivate_credits()

    def get_derivate_watch_list_data_per_quote_isin(self, str_quote_isin) -> dict:

        return self._my_table_sql_derivate_watch_list.get_derivate_watch_list_date_per_quote_isin(str_quote_isin)



if __name__ == "__main__":
    my_y_finance = myYFinance.MyYFinance()
    my_watch_list = MyDerivateWatchList(my_y_finance)
    my_watch_list.set_derivate_data_of_quote('US0378331005')
    my_watch_list.close_sql_data_base()

