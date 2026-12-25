# --------------------------------------------------------------------------------------------------
# 20261224 (December 24, 2026) Portfolio Rebalancing Suggestions
#
# This script reads every .csv file in the working directory at the time the script
# is run, in the format provided by some major brokerage houses when a single account
# is downloaded as a .csv file, and for each file indicates which equity is most
# lacking, in dollar terms, to keep the portfolio balanced per Dave Ashley's investment
# preferences (this is the equity that would be purchased in Dave Ashley's application
# of the script).  This script reflects Dave Ashley's investment preferences and is not
# investment advice.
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

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
print_hi('PyCharm')
