"""Main entry point for myDerivateWatchList."""

from myyfinance import myYFinance
from myderivatewatchlist import MyDerivateWatchList


if __name__ == '__main__':
    my_y_finance = myYFinance.MyYFinance()
    my_watch_list = MyDerivateWatchList(my_y_finance)
    my_watch_list.set_derivate_data_of_quote('US0378331005')
    my_watch_list.close_sql_data_base()
