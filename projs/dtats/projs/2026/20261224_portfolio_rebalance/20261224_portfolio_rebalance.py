# --------------------------------------------------------------------------------------------------
# 20261224 (December 24, 2026) Portfolio Rebalancing Suggestions
#
# This script reads every .csv file in the working directory at the time the script
# is run, in the format provided by some major brokerage houses when a single account
# is downloaded as a .csv file, and for each file indicates which equity is most
# lacking, in dollar terms, to keep the portfolio balanced per Dave Ashley's investment
# preferences (this is the equity that would be purchased in Dave Ashley's application
# of the script).  Positions that are not part of Dave Ashley's strategy are ignored,
# so that a portfolio might contain equities that are part of a standard strategy, as
# well as equities purchased for other reasons not related to the strategy.  This script
# reflects Dave Ashley's investment preferences and is not investment advice.
# --------------------------------------------------------------------------------------------------
# This script is provided under The Unlicense (<https://unlicense.org>), reproduced below.
# --------------------------------------------------------------------------------------------------
# This is free and unencumbered software released into the public domain.
#
# Anyone is free to copy, modify, publish, use, compile, sell, or
# distribute this software, either in source code form or as a compiled
# binary, for any purpose, commercial or non-commercial, and by any
# means.
#
# In jurisdictions that recognize copyright laws, the author or authors
# of this software dedicate any and all copyright interest in the
# software to the public domain.We make this dedication for the benefit
# of the public at large and to the detriment of our heirs and
# successors.We intend this dedication to be an overt act of
# relinquishment in perpetuity of all present and future rights to this
# software under copyright law.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
# OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
# ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
# OTHER DEALINGS IN THE SOFTWARE.
#
# For more information, please refer to <https://unlicense.org>
# --------------------------------------------------------------------------------------------------
# Neither this script nor the output of the script constitute investment advice.
# Additionally, the output of this script may contain errors; due to errors in the
# script, or errors in the Python interpreter or computing environment.
# --------------------------------------------------------------------------------------------------
import copy
import csv
import pathlib
import pprint
import sys

investment_strategy = [
                          {
                              "description" : "S&P 500 Index",
                              "weight"      : 5.0,
                              "equities"    : ["VOO", "IVV", "SPY", "RSP"]
                          },
                          {
                              "description" : "DJIA Index",
                              "weight"      : 5.0,
                              "equities"    : ["DIA", "DJD", "EDOW", "IYY"]
                          },
                          {
                              "description" : "NASDAQ-100 Index",
                              "weight"      : 4.0,
                              "equities"    : ["QQQ", "QQQM", "IQQ"]
                          },
                          {
                              "description" : "NASDAQ Composite Index",
                              "weight"      : 1.0,
                              "equities"    : ["ONEQ"]
                          },
                          {
                              "description" : "Russell 1000 Index",
                              "weight"      : 1.0,
                              "equities"    : ["IWD"]
                          },
                          {
                              # Notes: (1) This would need to be updated each year, as the Dogs of the Dow list changes.
                              #        (2) https://en.wikipedia.org/wiki/Dogs_of_the_Dow
                              #        (3) https://www.dogsofthedow.com/
                              #        (4) See the book by Michael B. O'Higgins, Beating the Dow:
                              #            https://www.amazon.com/Beating-Revised-Updated-Michael-OHiggins/dp/0066620473
                              "description" : "Dogs of the Dow",
                              "weight"      : 5.0,
                              "equities"    : ["VZ", "NKE", "CVX", "HD", "MCD", "UNH", "MRK", "PG", "IBM", "GS"]
                          },
                          {
                              "description" : "Dividend Equity",
                              "weight"      : 2.0,
                              "equities"    : ["FDVV", "VYM", "SCHD"]
                          },
                          {
                              "description" : "Quality Factor and Hard-to-Define Strategies",
                              "weight"      : 2.0,
                              "equities"    : ["VFMF", "TMFC", "FVAL"]
                          },
                          {
                              "description" : "Broad Market",
                              "weight"      : 1.0,
                              "equities"    : ["FNDB", "SCHB"]
                          },
                          {
                              "description" : "Small Cap Index",
                              "weight"      : 1.0,
                              "equities"    : ["IJR", "FESM", "SCHA"]
                          },
                          {
                              "description" : "Small Cap Growth",
                              "weight"      : 1.0,
                              "equities"    : ["VBK", "ISCG"]
                          },
                          {
                              "description" : "Small Cap Value",
                              "weight"      : 1.0,
                              "equities"    : ["VBR"]
                          },
                          {
                              "description" : "Mid Cap Index",
                              "weight"      : 1.0,
                              "equities"    : ["VO", "SCHM"]
                          },
                          {
                              "description" : "Mid Cap Growth",
                              "weight"      : 1.0,
                              "equities"    : ["VOT", "IJK"]
                          },
                          {
                              "description" : "Mid Cap Value",
                              "weight"      : 1.0,
                              "equities"    : ["VOE"]
                          },
                          {
                              "description" : "Large Cap Index",
                              "weight"      : 1.0,
                              "equities"    : ["OEF", "MGC", "VV"]
                          },
                          {
                              "description" : "Large Cap Growth",
                              "weight"      : 1.0,
                              "equities"    : ["FFLC", "FNDX", "FELC", "SCHG", "MGK"]
                          },
                          {
                              "description" : "Large Cap Value",
                              "weight"      : 1.0,
                              "equities"    : ["VTV", "SCHV"]
                          },
                          {
                              "description" : "Energy Sector",
                              "weight"      : 1.0,
                              "equities"    : ["XLE", "FENY", "VDE", "IXC"]
                          },
                          {
                              "description" : "Financial Sector (Including Brokerage Houses)",
                              "weight"      : 1.0,
                              "equities"    : ["XLF", "VFH", "IYF", "FNCL"]
                          },
                          {
                              "description" : "Health Care Sector",
                              "weight"      : 1.0,
                              "equities"    : ["FHLC", "VHT"]
                          },
                          {
                              "description" : "Industrial Sector",
                              "weight"      : 1.0,
                              "equities"    : ["XLI", "VIS", "FIDU"]
                          },
                          {
                              "description" : "Information Technology Sector",
                              "weight"      : 1.0,
                              "equities"    : ["VGT", "FTEC"]
                          },
                          {
                              "description" : "Insurance Sector",
                              "weight"      : 2.0,
                              "equities"    : ["IAK", "KBWP", "KIE"]
                          },
                          {
                              "description" : "International Sector",
                              "weight"      : 2.0,
                              "equities"    : ["FNDF", "FENI", "IDV"]
                          },
                          {
                              "description" : "Pharmaceutical Sector",
                              "weight"      : 1.0,
                              "equities"    : ["FTXH"]
                          },
                          {
                              "description" : "Semiconductor Sector",
                              "weight"      : 2.0,
                              "equities"    : ["SMH", "SOXQ", "FTXL", "SOXX"]
                          },
                          {
                              "description" : "Technology Sector",
                              "weight"      : 1.0,
                              "equities"    : ["XLK", "IYW"]
                          },
                          {
                              "description" : "Utilities Sector",
                              "weight"      : 2.0,
                              "equities"    : ["VPU", "FUTY", "IDU"]
                          }
                     ]

# Line length for console output.
k_line_len = 80

# Prints horizontal line to console.
def hline():
    print("-" * k_line_len)

# Main script.
hline()
print("Execution begins.")
hline()

# Check for duplicates in the strategy list.  Duplicates are not always problematic,
# but they should be identified in case they are significant.
print("Checking for duplicate equities in investment strategy table.")
duplicate_check_dictionary = {}
n_duplicates_found = 0
duplicate_check_index = 0
for minidict in investment_strategy:
    equities_list = minidict["equities"]
    equities_list_len = float(len(equities_list))
    for equity in equities_list:
        if equity in duplicate_check_dictionary:
            print(f"Duplicate {equity} at investment_strategy[{duplicate_check_index}], first occurrence at investment_strategy[{duplicate_check_dictionary[equity]}].")
            n_duplicates_found += 1
        else:
            duplicate_check_dictionary[equity] = duplicate_check_index
    duplicate_check_index += 1
if n_duplicates_found == 0:
    print("No duplicate equities found.")
elif n_duplicates_found == 1:
    print(f"Found {n_duplicates_found} duplicate equity.")
else:
    print(f"Found {n_duplicates_found} duplicate equities.")
hline()

# Assign weights to each equity.  A given equity may appear in more than one list.
weighting = {}
for minidict in investment_strategy:
    equities_list = minidict["equities"]
    equities_list_len = float(len(equities_list))
    for equity in equities_list:
        if equity in weighting:
            weighting[equity] += minidict["weight"] / equities_list_len
        else:
            weighting[equity] = minidict["weight"] / equities_list_len

# Adjust the weights to sum to 1.
sum = 0
for weight in weighting:
    sum += weighting[weight]

for weight in weighting:
    weighting[weight] /= sum

# Sort by ticker.
weighting = dict(sorted(weighting.items()))

# Print the list of weights.
print("Equity weights of the ideal portfolio embedded into this Python script,\nsorted by ticker:\n")
print("Number     Ticker  Weight")
print("---------  ------  ---------")
total = 0.0
idx = 1
for weight in weighting:
    print(f"{idx:3} / {len(weighting):3}  {weight:<6s}  {weighting[weight] * 100:8.4f}%")
    total += weighting[weight]
    idx += 1
print(f"Total:             {total * 100:8.4f}%")
hline()

# Announce the current working directory.
print("Current working directory:", pathlib.Path.cwd(), sep="\n    ")
hline()

# Get list of CSV files in current directory.
csv_file_list = list(pathlib.Path.cwd().rglob("*.csv"))

# If there are no files, nuke the script.
if len(csv_file_list) == 0:
    print("No .csv files found.  Nothing to do.")
    hline()
    sys.exit()

# Emit the list of files.
print(".csv files found:")
for filename in csv_file_list:
    print("   ", filename)
hline()

#Process each file.
for filename in csv_file_list:
    print("Reading:", filename)

    # utf-8-sig rather than utf-8 used because utf-8-sig removes byte order mark at
    # start of file.  CSV files from Fidelity and some others have byte order mark.
    with open(filename, mode="r", newline="", encoding="utf-8-sig") as file:
        # Clear list from previous iteration.
        csv_line_list = []

        # Start reading sequence.
        reader = csv.reader(file)

        #Form a list of rows, with each row being a list (list of lists).
        for row in reader:
            csv_line_list.append(copy.deepcopy(row))
        print(f"{len(csv_line_list)} rows read.")

        # Done with the open file, can let it close.  This happens automatically
        # when the "with" block is exited.

    # Try to categorize the file based on distinguishing characteristics.  Every
    # brokerage house seems to do it slightly differently.  Are looking to infer or
    # extract:
    #   a)Brokerage house.
    #   b)Account number.
    #   c)Security.
    #   d)Current price.
    #   e)Quantity.
    #   f)Current value.
    if len(csv_line_list) > 0:
        if ((csv_line_list[0][0] == "Account Summary") and
                (len(csv_line_list) >= 11
                 and csv_line_list[10][0] == "Symbol"
                 and csv_line_list[10][1] == "Last Price $"
                 and csv_line_list[10][5] == "Qty #"
                 and csv_line_list[10][9] == "Value $")
                 ):
            broker_identity = "E-Trade"
        elif (csv_line_list[0][0] == "Account number"
                 and csv_line_list[0][2] == "Symbol"
                 and csv_line_list[0][4] == "Quantity"
                 and csv_line_list[0][5] == "Last price"
                 and csv_line_list[0][7] == "Current value"
                 ):
            broker_identity = "Fidelity"
        elif (csv_line_list[0][0].startswith("Exported on:") and
                csv_line_list[2][0].startswith("Selected account(s): ") and
                (len(csv_line_list) >= 10
                 and csv_line_list[9][0] == "Positions"
                 and csv_line_list[9][1] == "Quantity"
                 and csv_line_list[9][2] == "Price"
                 and csv_line_list[9][3] == "Value")
                 ):
            broker_identity = "Merrill"
        elif (csv_line_list[0][0].startswith("Positions for account ") and
                (len(csv_line_list) >= 3
                 and csv_line_list[2][0] == "Symbol"
                 and csv_line_list[2][2] == "Qty (Quantity)"
                 and csv_line_list[2][3] == "Price"
                 and csv_line_list[2][6] == "Mkt Val (Market Value)")
                 ):
            broker_identity = "Schwab"
        else:
            # print(csv_line_list[0])
            broker_identity = None
    else:
        broker_identity = None

    # For each broker, go through and extract the information.  This should probably
    # logically be combined into the if-else above, but trying to keep it in
    # manageable chunks without introducing functions.
    #
    # The output is the following:
    #    a)broker_identify : broker string or None.
    #    b)account_number  : the account number, or as much as we know, or None
    #                        if it could not be determined reliably.
    #    c)csv_ticker_dict : dictionaries, with each dictionary containing a
    #                        sub-dictionary.
    #                        key                        : string, ticker
    #                        subdictionary quantity     : float, number of shares.
    #                        subdictionary price        : float, current price.
    #                        subdictionary cost_basis   : float, total cost basis.
    #                        subdictionary value_dollar : float, total value of the position.
    #
    print("Broker identity:", broker_identity)
    if broker_identity == "E-Trade":
        # Try to extract the account number.
        account_number = csv_line_list[2][0]
        print("Account number:", account_number)

        # Grab holdings into a list.  There will be some entries corresponding
        # to holdings that don't have a ticker symbol (CDs) and lots of entries
        # that don't correspond to anything we have a weight for.
        csv_ticker_dict = {}
        line_no = 11
        while (line_no < len(csv_line_list)
            and len(csv_line_list[line_no]) >= 2
            and csv_line_list[line_no][0] != ""
            and not csv_line_list[line_no][0].startswith("CASH")
            and not csv_line_list[line_no][0].startswith("TOTAL")
            and not csv_line_list[line_no][1] == ""):

            #print(line_no)
            csv_ticker = csv_line_list[line_no][0]
            #print(csv_ticker)
            quantity = float(csv_line_list[line_no][5])
            #print(quantity)
            price = float(csv_line_list[line_no][1])
            #print(price)
            cost_basis = float(csv_line_list[line_no][6]) * quantity
            #print(cost_basis)
            value_dollar = float(csv_line_list[line_no][9])
            #print(value_dollar)

            dictionary_entry = {"quantity"     : quantity,
                                "price"        : price,
                                "cost_basis"   : cost_basis,
                                "value_dollar" : value_dollar}

            csv_ticker_dict[copy.deepcopy(csv_ticker)] = copy.deepcopy(dictionary_entry)
            line_no += 1
        hline()
    elif broker_identity == "Fidelity":
        if len(csv_line_list) >= 2:
            account_number = csv_line_list[1][0]
        else:
            account_number = None
        print("Account number:", account_number)

        # Grab holdings into a list.  There will be some entries corresponding
        # to holdings that don't have a ticker symbol (CDs) and lots of entries
        # that don't correspond to anything we have a weight for.
        csv_ticker_dict = {}
        line_no = 1
        while (line_no < len(csv_line_list)
            and len(csv_line_list[line_no]) >= 3
            and csv_line_list[line_no][2] != "Pending activity"
            and not csv_line_list[line_no][0] == ""):

            #print(line_no)
            csv_ticker = csv_line_list[line_no][2]
            #print(csv_ticker)
            if csv_line_list[line_no][4] != "":
                quantity = float(csv_line_list[line_no][4])
            else:
                quantity = 0.0
            #print(quantity)
            if csv_line_list[line_no][5]  not in ["", "--"]:
                price = float(csv_line_list[line_no][5].replace("$", ""))
            else:
                price = 0.0
            #print(price)
            if csv_line_list[line_no][13]  not in ["", "--"]:
                cost_basis = float(csv_line_list[line_no][13].replace("$", ""))
            else:
                cost_basis = 0.0
            #print(cost_basis)
            if csv_line_list[line_no][7] not in ["", "--"]:
                value_dollar = float(csv_line_list[line_no][7].replace("$", ""))
            else:
                value_dollar = 0.0
            #print(value_dollar)

            dictionary_entry = {"quantity"     : quantity,
                                "price"        : price,
                                "cost_basis"   : cost_basis,
                                "value_dollar" : value_dollar}

            csv_ticker_dict[copy.deepcopy(csv_ticker)] = copy.deepcopy(dictionary_entry)
            line_no += 1

        hline()
    elif broker_identity == "Merrill":
        if len(csv_line_list) >= 3:
            account_number = csv_line_list[2][0].replace("Selected account(s): ", "")
        else:
            account_number = None
        print("Account number:", account_number)

        # Grab holdings into a list.  There will be some entries corresponding
        # to holdings that don't have a ticker symbol (CDs) and lots of entries
        # that don't correspond to anything we have a weight for.
        csv_ticker_dict = {}

        # Skip until "Positions"
        line_no = 0
        while (line_no < len(csv_line_list)
            and (len(csv_line_list[line_no]) == 0 or (len(csv_line_list[line_no]) >= 1
            and csv_line_list[line_no][0] != "Positions"))):
            line_no += 1
        if line_no < len(csv_line_list):
            line_no += 1

        while (line_no < len(csv_line_list)
            and len(csv_line_list[line_no]) >= 2
            and csv_line_list[line_no][0] != ""
            and csv_line_list[line_no][0] != ""
            and csv_line_list[line_no][0] != "Total"):

            #print(line_no)
            quantity = csv_line_list[line_no][1]
            if quantity == "" or quantity == "--" or float(quantity) == 0.0:
                line_no += 1
                continue
            quantity = float(csv_line_list[line_no][1])
            #print(quantity)
            potential_ticker = csv_line_list[line_no][0]
            csv_ticker = potential_ticker[0:potential_ticker.find(" ")]
            #print(csv_ticker)
            price = float(csv_line_list[line_no][2].replace("$", "").replace(",", ""))
            #print(price)
            cost_basis = csv_line_list[line_no][5]
            if cost_basis == "" or cost_basis == "--" or float(cost_basis.replace("$", "").replace(",", "")) == 0.0:
                line_no += 1
                continue
            cost_basis = float(csv_line_list[line_no][5].replace("$", "").replace(",", ""))
            #print(cost_basis)
            value_dollar = float(csv_line_list[line_no][2].replace("$", "").replace(",", ""))
            dictionary_entry = {"quantity" : quantity,}
            #print(value_dollar)

            dictionary_entry = {"quantity"     : quantity,
                                "price"        : price,
                                "cost_basis"   : cost_basis,
                                "value_dollar" : value_dollar}

            csv_ticker_dict[copy.deepcopy(csv_ticker)] = copy.deepcopy(dictionary_entry)
            line_no += 1

        hline()
    elif broker_identity == "Schwab":
        account_number = csv_line_list[0][0].replace("Positions for account ", "")
        account_number = account_number[0:account_number.find(" as of ")]
        print("Account number:", account_number)

        # Grab holdings into a list.  There will be some entries corresponding
        # to holdings that don't have a ticker symbol (CDs) and lots of entries
        # that don't correspond to anything we have a weight for.
        csv_ticker_dict = {}
        line_no = 3
        while (line_no < len(csv_line_list)
            and len(csv_line_list[line_no]) >= 2
            and csv_line_list[line_no][0] != ""
            and csv_line_list[line_no][0] != "Cash & Cash Investments"
            and csv_line_list[line_no][0] != "Positions Total"
            and not csv_line_list[line_no][1] == ""):

            #print(line_no)
            csv_ticker = csv_line_list[line_no][0]
            #print(csv_ticker)
            quantity = float(csv_line_list[line_no][2])
            #print(quantity)
            price = csv_line_list[line_no][3].replace("$", "").replace(",", "")
            if price in ["N/A", "", "-", "--", "---"]:
                line_no += 1
                continue
            else:
                price = float(csv_line_list[line_no][3].replace("$", "").replace(",", ""))
            #print(price)
            cost_basis = csv_line_list[line_no][9].replace("$", "").replace(",", "")
            if cost_basis in ["", "--", "N/A"]:
                cost_basis = 0.0
            else:
                cost_basis = float(cost_basis)
            #print(cost_basis)
            value_dollar = float(csv_line_list[line_no][6].replace("$", "").replace(",", ""))
            #print(value_dollar)

            dictionary_entry = {"quantity"     : quantity,
                                "price"        : price,
                                "cost_basis"   : cost_basis,
                                "value_dollar" : value_dollar}

            csv_ticker_dict[copy.deepcopy(csv_ticker)] = copy.deepcopy(dictionary_entry)
            line_no += 1
        hline()
    else:
        # Couldn't identify.
        print("Could not identify CVS file.  Skipping.")
        hline()

    # Print the ticker dictionary
    print("Raw unsorted data collected from CSV (CD and mutual fund cost bases may be")
    print("incorrect). This is the starting working set.\n")
    print("Num Ticker Quantity    Price     Value     Cost Basis")
    print("--- ------ ----------- --------- --------- ----------")
    index = 1
    for dict_entry_key, dict_entry_val in csv_ticker_dict.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["quantity"]:11.4f}", end="")
        print(f" {dict_entry_val["price"]:9.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:9.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:10.2f}", end="")
        print()
        index += 1
    hline()

    # Delete dictionary entries that don't correspond to ticker we
    # care about.
    print("Deleting equities not part of ideal portfolio from the working set:\n")
    csv_ticker_dict_copy = copy.deepcopy(csv_ticker_dict)
    for dict_entry_key in csv_ticker_dict_copy:
        if dict_entry_key not in weighting:
            print(f"Deleting \"{dict_entry_key}\" from working set.")
            csv_ticker_dict.pop(dict_entry_key)
    print("Rows remaining:", len(csv_ticker_dict))
    hline()

    # Print the unsorted rows.
    print("Working set, unsorted, with equities not part of ideal portfolio deleted:\n")
    print("Num Ticker Quantity    Price     Value     Cost Basis")
    print("--- ------ ----------- --------- --------- ----------")
    index = 1
    for dict_entry_key, dict_entry_val in csv_ticker_dict.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["quantity"]:11.4f}", end="")
        print(f" {dict_entry_val["price"]:9.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:9.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:10.2f}", end="")
        print()
        index += 1
    hline()

    # Sort the dictionary.
    csv_ticker_dict = dict(sorted(csv_ticker_dict.items()))

    # Print the sorted rows.
    print("Working set, sorted by ticker, with equities not part of ideal portfolio\ndeleted:\n")
    print("Num Ticker Quantity    Price     Value     Cost Basis")
    print("--- ------ ----------- --------- --------- ----------")
    index = 1
    for dict_entry_key, dict_entry_val in csv_ticker_dict.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["quantity"]:11.4f}", end="")
        print(f" {dict_entry_val["price"]:9.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:9.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:10.2f}", end="")
        print()
        index += 1
    hline()

    # Total up the portfolio total value and cost basis for securities we care
    # about.
    portfolio_value_total = 0.0
    portfolio_cost_basis_total = 0.0
    for dict_entry_key, dict_entry_val in csv_ticker_dict.items():
        portfolio_value_total += dict_entry_val["value_dollar"]
        portfolio_cost_basis_total += dict_entry_val["cost_basis"]
    print(f"Ideal portfolio value total      : {portfolio_value_total:10.2f}")
    print(f"Ideal portfolio cost basis total : {portfolio_cost_basis_total:10.2f}")
    hline()

    # Form a new dictionary, augmented with the following fields:
    #    a)Ideal value.
    #    b)Ideal cost basis.
    #    c)Value delta.
    #    d)Cost basis delta.
    # However, we also need to consider the possibility that a security is mentioned
    # in the strategy but isn't present at all in the portfolio.  We need to add
    # entries there.
    csv_ticker_dict_augmented = copy.deepcopy(csv_ticker_dict)

    print("Adding equities part of ideal portfolio but not already in working set\nto working set:\n")
    if len(csv_ticker_dict_augmented) >= 0:  #Only do this if at least 1 portfolio position
        for weight in weighting:
            if weight not in csv_ticker_dict_augmented:
                print(f"Adding {weight}.")
                dict_to_add = copy.deepcopy({"quantity" : 0.0, "price" : 0.0, "value_dollar" : 0.0, "cost_basis" : 0.0})
                csv_ticker_dict_augmented[weight] = dict_to_add
    hline()

    #Re-sort the dictionary.
    csv_ticker_dict_augmented = dict(sorted(csv_ticker_dict_augmented.items()))

    for dict_entry_key, dict_entry_val in csv_ticker_dict_augmented.items():
        csv_ticker_dict_augmented[dict_entry_key]["ideal_value"] = \
            portfolio_value_total * weighting[dict_entry_key]
        csv_ticker_dict_augmented[dict_entry_key]["ideal_cost_basis"] = \
            portfolio_cost_basis_total * weighting[dict_entry_key]
        csv_ticker_dict_augmented[dict_entry_key]["value_delta"] = \
            csv_ticker_dict_augmented[dict_entry_key]["value_dollar"] - \
                csv_ticker_dict_augmented[dict_entry_key]["ideal_value"]
        csv_ticker_dict_augmented[dict_entry_key]["cost_basis_delta"] = \
            csv_ticker_dict_augmented[dict_entry_key]["cost_basis"] - \
                csv_ticker_dict_augmented[dict_entry_key]["ideal_cost_basis"]


    # Print the new dictionary.  This should be sorted by ticker symbol.
    print("Working set, sorted by ticker, with value and cost basis (actual, ideal,\nand delta):\n")
    print("Num Ticker Value Delta Value Actual Value Ideal Cost Basis Delta Cost Basis Actual Cost Basis Ideal")
    print("--- ------ ----------- ------------ ----------- ---------------- ----------------- ----------------")
    index = 1
    for dict_entry_key, dict_entry_val in csv_ticker_dict_augmented.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["value_delta"]:11.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:12.2f}", end="")
        print(f" {dict_entry_val["ideal_value"]:11.2f}", end="")
        print(f" {dict_entry_val["cost_basis_delta"]:16.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:17.2f}", end="")
        print(f" {dict_entry_val["ideal_cost_basis"]:16.2f}", end="")
        print()
        index += 1
    hline()

    # Sort the working set by Value Delta, ascending, and emit.  This will give the ability
    # to identify the most needy equities, by value, for potential purchase.  Although the
    # script does identify the minimums separately, the minimum might not be chosen for
    # purchase, so it is useful to have a sorted list.
    ws_sorted_by_value_delta_ascending = copy.deepcopy(csv_ticker_dict_augmented)
    ws_sorted_by_value_delta_ascending = dict(sorted(ws_sorted_by_value_delta_ascending.items(),
                                              key=lambda item: item[1]["value_delta"]))
    print("Working set, sorted by \"Value Delta\", with value and cost basis (actual, ideal,\nand delta):\n")
    print("Num Ticker Value Delta Value Actual Value Ideal Cost Basis Delta Cost Basis Actual Cost Basis Ideal")
    print("--- ------ ----------- ------------ ----------- ---------------- ----------------- ----------------")
    index = 1
    for dict_entry_key, dict_entry_val in ws_sorted_by_value_delta_ascending.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["value_delta"]:11.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:12.2f}", end="")
        print(f" {dict_entry_val["ideal_value"]:11.2f}", end="")
        print(f" {dict_entry_val["cost_basis_delta"]:16.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:17.2f}", end="")
        print(f" {dict_entry_val["ideal_cost_basis"]:16.2f}", end="")
        print()
        index += 1
    hline()

    # Sort the working set by Cost Basis Delta, ascending, and emit.  This will give the ability
    # to identify the most needy equities, by cost basis, for potential purchase.  Although the
    # script does identify the minimums separately, the minimum might not be chosen for
    # purchase, so it is useful to have a sorted list.
    ws_sorted_by_cost_basis_delta_ascending = copy.deepcopy(csv_ticker_dict_augmented)
    ws_sorted_by_cost_basis_delta_ascending = dict(sorted(ws_sorted_by_cost_basis_delta_ascending.items(),
                                                   key=lambda item: item[1]["cost_basis_delta"]))
    print("Working set, sorted by \"Cost Basis Delta\", with value and cost basis (actual,\nideal, and delta):\n")
    print("Num Ticker Value Delta Value Actual Value Ideal Cost Basis Delta Cost Basis Actual Cost Basis Ideal")
    print("--- ------ ----------- ------------ ----------- ---------------- ----------------- ----------------")
    index = 1
    for dict_entry_key, dict_entry_val in ws_sorted_by_cost_basis_delta_ascending.items():
        print(f"{index:>3}", end="")
        print(f" {dict_entry_key:>6}", end="")
        print(f" {dict_entry_val["value_delta"]:11.2f}", end="")
        print(f" {dict_entry_val["value_dollar"]:12.2f}", end="")
        print(f" {dict_entry_val["ideal_value"]:11.2f}", end="")
        print(f" {dict_entry_val["cost_basis_delta"]:16.2f}", end="")
        print(f" {dict_entry_val["cost_basis"]:17.2f}", end="")
        print(f" {dict_entry_val["ideal_cost_basis"]:16.2f}", end="")
        print()
        index += 1
    hline()

    # Calculate and print the most necessary symbols by value and cost basis.
    print(f"For {broker_identity} account \"{account_number}\" described in\n\"{filename}\":")

    first_time = True
    local_min = 0.0
    local_min_ticker = None
    for dict_entry_key, dict_entry_val in csv_ticker_dict_augmented.items():
        if first_time:
            local_min = dict_entry_val["value_delta"]
            local_min_ticker = dict_entry_key
            first_time = False
        if dict_entry_val["value_delta"] < local_min:
            local_min = dict_entry_val["value_delta"]
            local_min_ticker = dict_entry_key
    print(f"    {local_min_ticker} should be purchased by value (${-local_min:.2f} lagging).")

    first_time = True
    local_min = 0.0
    local_min_ticker = None
    for dict_entry_key, dict_entry_val in csv_ticker_dict_augmented.items():
        if first_time:
            local_min = dict_entry_val["cost_basis_delta"]
            local_min_ticker = dict_entry_key
            first_time = False
        if dict_entry_val["cost_basis_delta"] < local_min:
            local_min = dict_entry_val["cost_basis_delta"]
            local_min_ticker = dict_entry_key
    print(f"    {local_min_ticker} should be purchased by cost basis (${-local_min:.2f} lagging).")

    hline()

    # Nuke data to prevent trouble on next loop iteration.
    csv_ticker_dict = {}
    csv_ticker_dict_copy = {}
    csv_ticker_dict_augmented = {}
    portfolio_value_total = 0.0
    portfolio_cost_basis_total = 0.0
    account_number = None
    ws_sorted_by_value_delta_ascending = {}
    ws_sorted_by_cost_basis_delta_ascending = {}

print("Execution ends.")
hline()
