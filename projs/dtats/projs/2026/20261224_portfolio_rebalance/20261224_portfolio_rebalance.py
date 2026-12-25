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
                              "weight"      : 5.0,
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
                              "weight"      : 2.0,
                              "equities"    : ["FNDB"]
                          },
                          {
                              "description" : "Small Cap Index",
                              "weight"      : 1.0,
                              "equities"    : ["IJR", "VB", "SCHA"]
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
                              "description" : "Industrial Sector",
                              "weight"      : 1.0,
                              "equities"    : ["XLI", "VIS", "FIDU"]
                          },
                          {
                              "description" : "Information Technology Sector",
                              "weight"      : 1.0,
                              "equities"    : ["VGT", "XLK", "IYW"]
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
                              "equities"    : ["VGT", "XLK"]
                          },
                          {
                              "description" : "Utilities Sector",
                              "weight"      : 2.0,
                              "equities"    : ["XLU", "FUTY", "IDU"]
                          }
                     ]

# Line length for console output.
k_line_len = 80

# Prints horizontal line to console.
def hline():
    print("-" * k_line_len)

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

# Main script.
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
print("Number     Ticker  Weight")
print("---------  ------  ---------")
idx = 1
for weight in weighting:
    print(f"{idx:3} / {len(weighting):3}  {weight:<6s}  {weighting[weight] * 100:8.4f}%")
    idx += 1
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
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        #To-do, buffer the entire file for further analysis, rather than doing it on the fly.
        #A list of lists is probably the right construct.
        reader = csv.reader(file)
        for row in reader:
            print(row)  # e.g., ['Alice', '30', 'Engineer']

    hline()