# --------------------------------------------------------------------------------------------------
# 20261217 (December 17, 2026) Stock and ETF Suitability Analysis
#
# This script uses Yfinance to examine the metrics of a canned group of stocks and ETFs
# to determine which ones might be the most suitable for inclusion or
# heavier weighting in Dave Ashley's portfolio (*).  The list to be considered is
# embedded in the script.  The script also determines which stocks from the DJIA
# components are likely to be (**) the Dogs of the Dow, based on the dividend yield
# provied by Yfinance.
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
# The output of this script may contain errors; due to errors in the script, errors
# in the data provided by Yfinance, or errors in the Python interpreter or computing
# environment.
# --------------------------------------------------------------------------------------------------
# NOTES:
# (*)     : A possibly naive assessment is that the rate of return for the
#           past 5 years might be a reasonable indication of probable future
#           performance.  The underlying assumptions may be flawed, and this script
#           and the methodology are not investment advice.
# (**)    : The algorithm employed is back-of-the-napkin and might not represent the
#           correct Dogs of the Dow selection criteria.  This script and the methodology
#           are not investment advice.
# --------------------------------------------------------------------------------------------------
import copy
import datetime
import html
import math
import yfinance as yf

# The list and the category are manually updated.  This essentially represents a list
# of investments to obtain data for from Yfinance.  Only symbol and category are used
# (instead, similar information is obtained from Yfinance).  description and remarks
# came from a Word document containing manually collected data that was the starting
# point for this script, which is why they aren't used.
stocks_etfs_funds =  \
        [
            {
                'symbol':      'DGRO',
                'description': 'iShares Core Dividend Growth ETF',
                'remarks':     'U.S. equities with dividend growth.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'DON',
                'description': 'Wisdomtree US Midcap Dividend Fund',
                'remarks':     'Seeks to track the WisdomTree U.S. MidCap Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'DVY',
                'description': 'iShares Select Dividend ETF',
                'remarks':     'Seeks to track the investment results of an index '
                               'composed of relatively high dividend paying U.S. equities.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'FDRR',
                'description': 'Fidelity Dividend ETF for Rising Rates',
                'remarks':     'Seeks to match Fidelity Dividend Index for Rising Rates.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'FDVV',
                'description': 'Fidelity High Dividend ETF',
                'remarks':     'Seeks to match Fidelity High Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'FVD',
                'description': 'First Trust Value Line Dividend Index Fund',
                'remarks':     'Seeks to track the Value Line Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'NOBL',
                'description': 'Proshares S&P 500 Dividend Aristocrats ETF',
                'remarks':     'S&P 500 stocks with dividend growth.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'SCHD',
                'description': 'Schwab US Dividend Equity ETF',
                'remarks':     'Seeks to track as closely as possible the Dow Jones U.S. '
                               'Dividend 100 Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'SDY',
                'description': 'State Street SPDR S&P Dividend ETF',
                'remarks':     'Seeks to track the performance of S&P High Yield '
                               'Dividend Aristocrats Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'SPHD',
                'description': 'Invesco S&P High Div Low Volatility ETF',
                'remarks':     'Seeks to track the S&P 500 Low Volatility High Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'SWDSX',
                'description': 'Schwab Dividend Equity',
                'remarks':     'Seeks income and capital appreciation.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'VIG',
                'description': 'Vanguard Dividend Appreciation ETF',
                'remarks':     'Seeks to track the S&P U.S. Dividend Growers Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'VYM',
                'description': 'Vanguard High Dividend Yield ETF',
                'remarks':     'Seeks to track the FTSE High Dividend Yield Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'ANGL',
                'description': 'Vaneck Fallen Angel High Yield Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'FALN',
                'description': 'iShares Fallen Angels USD Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'FBND',
                'description': 'Fidelity Total Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'FDHY',
                'description': 'Fidelity Enhanced High Yield ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'IEF',
                'description': 'iShares 7-10 Year Treasury Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'IFLN',
                'description': 'Invesco Bloomberg Enhanced Fallen Angels ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'JNK',
                'description': 'State Street SPDR Bloomberg High Yield Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'SHYG',
                'description': 'iShares 0-5 Year High Yield Corporate Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'SCYB',
                'description': 'Schwab High Yield Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'SJNK',
                'description': 'State Street SPDR Bloomberg Short Term High Yield Bond ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'SPHY',
                'description': 'State Street SPDR Portfolio High Yield Bond Index ETF',
                'remarks':     '',
                'category':    'Income::Bond'
            },
            {
                'symbol':      'FYEE',
                'description': 'Fidelity Yield Enhanced Equity ETF',
                'remarks':     'Seeks income while preserving opportunities for '
                               'capitalappreciation.Some derivatives usage, so Fidelity required '
                               'designated investments agreement.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'GPIQ',
                'description': 'Goldman Sachs NASDAQ 100 Prm Inc ETF',
                'remarks':     'Seeks current income while maintaining prospects '
                               'for capital appreciation.  Utilizes equities plus options.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'JEPI',
                'description': 'Jpmorgan Equity Premium Income ETF',
                'remarks':     'Seeks current income while maintaining prospects '
                               'for capital appreciation.  Utilizes equities plus options.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'QQA',
                'description': 'Invesco QQQ Income Advantage ETF',
                'remarks':     'Seeks total return through current income and long-term '
                               'growth of capital.  Uses options as part of the strategy.  May be '
                               'higher risk than typical.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'RSPA',
                'description': 'Invesco S&P 500 Equal Weight Income Advantage ETF',
                'remarks':     'Seeks total return through current income and long-term '
                               'growth of capital.  Utilizes equities plus options.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'SPHIX',
                'description': 'Fidelity High Income Fund',
                'remarks':     'Seeks a high level of current income. Growth of capital may also be considered.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'UTG',
                'description': 'Reaves Utility Income Closed Fund',
                'remarks':     'Seeks to provide a high level of after-tax income and '
                               'total return consisting primarily of tax-advantaged dividend income '
                               'and capital appreciation.  Mostly preferred stocks in utility '
                               'industry,with some options, both defensive and speculative.',
                'category':    'Income::Stocks'
            },
            {
                'symbol':      'FAMRX',
                'description': 'Fidelity Asset Manager 85%',
                'remarks':     'Seeks to maximize total return over the long term by allocating its '
                               'assets among stocks, bonds, short-term instruments, and other investments.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'FMAG',
                'description': 'Fidelity Magellan ETF',
                'remarks':     'Growth.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'ILCG',
                'description': 'iShares Morningstar Growth ETF',
                'remarks':     'Seeks to track investment results of the Morningstar USLarge-CapBroad '
                               'Growth Index.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'SWANX',
                'description': 'Schwab Core Equity',
                'remarks':     'Seeks long-term capital growth.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'TMFC',
                'description': 'Motley Fool 100 Index ETF',
                'remarks':     'Seeks to track the Motley Fool 100 Index.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'VFMF',
                'description': 'Vanguard US Multifactor Fund ETF',
                'remarks':     'Seeks to provide long-term capital appreciation by investing '
                               'in stocks with relatively strong recent performance, '
                               'strong fundamentals, and low prices relative to fundamentals as '
                               'determined by the advisor.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'VUG',
                'description': 'Vanguard Morningstar Growth ETF',
                'remarks':     'CRSP US Large Cap Growth Index.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'FBCG',
                'description': 'Fidelity Blue Chip Growth ETF',
                'remarks':     '',
                'category':    'Growth::Blue Chip'
            },
            {
                'symbol':      'SWSCX',
                'description': 'Schwab Small-Cap Equity',
                'remarks':     'Seeks long-term capital growth.',
                'category':    'Growth::Small-Cap'
            },
            {
                'symbol':      'VBK',
                'description': 'Vanguard Morningstar Small-Cap Growth ETF',
                'remarks':     'Seeks to track performance of CRSP US Small Cap GrowthIndex. Recommend '
                               'limited purchases due to limited appreciation and yield.',
                'category':    'Growth::Small-Cap'
            },
            {
                'symbol':      'VOT',
                'description': 'Vanguard Morningstar Mid-Cap Growth ETF',
                'remarks':     'Seeks to track the CRSP US Mid Cap Growth Index.',
                'category':    'Growth::Mid-Cap'
            },
            {
                'symbol':      'FFLC',
                'description': 'Fidelity Fundamantal Large Cap Core ETF',
                'remarks':     'Long term growth of capital, large cap equities.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'FFLG',
                'description': 'Fidelity Fundamental Large Cap Growth ETF',
                'remarks':     'Seeks long-term capital appreciation.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'LGILX',
                'description': 'Schwab Large Cap Growth Opportunities Fund',
                'remarks':     'Seeks to track the CRSP US Mega Cap Growth Index.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'MGK',
                'description': 'Vanguard Morningstar Mega Cap Growth ETF',
                'remarks':     'Seeks to track the CRSP US Mega Cap Growth Index.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'SCHG',
                'description': 'Schwab US Large-Cap Growth ETF',
                'remarks':     'Seeks to track total return of Dow Jones U.S. Large-Cap '
                               'Growth Total Stock Market Index.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'SWLGX',
                'description': 'Schwab US Large-Cap Growth Idx',
                'remarks':     'Seeks to track the Russell 1000 Growth Index.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'SWLSX',
                'description': 'Schwab Large-Cap Growth',
                'remarks':     'Seeks long-term capital growth.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'IWF',
                'description': 'iShares Russell 1000 Growth ETF',
                'remarks':     'Seeks to track results of Russell 1000 Growth Index.',
                'category':    'Growth::Russell 1000'
            },
            {
                'symbol':      'VONG',
                'description': 'Vanguard Russell 1000 Growth ETF',
                'remarks':     'Seeks to track performance of a benchmark index that '
                               'measures the investment return of large-capitalization growth stocks in '
                               'theUnitedStates.',
                'category':    'Growth::Russell 1000'
            },
            {
                'symbol':      'IWO',
                'description': 'iShares Russell 2000 Growth ETF',
                'remarks':     'Seeks to track the investment results of the Russell 2000 Growth Index.',
                'category':    'Growth::Russell 2000'
            },
            {
                'symbol':      'IVW',
                'description': 'iShares S&P 500 Growth ETF',
                'remarks':     'Seeks to track the investment results of the S&P 500 Growth Index.',
                'category':    'Growth::S&P 500'
            },
            {
                'symbol':      'LGPIX',
                'description': 'ProFunds Large Cap Growth Fund Investor Class',
                'remarks':     'Seeks to track the investment results of the S&P 500 Growth Index.',
                'category':    'Growth::S&P 500'
            },
            {
                'symbol':      'RPG',
                'description': 'Invesco S&P 500 Pure Growth ETF',
                'remarks':     'Seeks to track the S&P 500 Pure Growth Index.',
                'category':    'Growth::S&P 500'
            },
            {
                'symbol':      'SPYG',
                'description': 'State Street SPDR Portfolio S&P 500 Growth ETF',
                'remarks':     'Seeks to track the S&P 500 Growth Index.',
                'category':    'Growth::S&P 500'
            },
            {
                'symbol':      'VOOG',
                'description': 'Vanguard S&P 500 Growth ETF',
                'remarks':     'Seeks to track the S&P 500 Growth Index.',
                'category':    'Growth::S&P 500'
            },
            {
                'symbol':      'FDLO',
                'description': 'Fidelity Low Volatility Factor ETF',
                'remarks':     'Seeks to track the Fidelity U.S. Low Volatility Factor Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'FNDB',
                'description': 'Schwab Fundamental U.S. Broad Market ETF',
                'remarks':     'Seeks to track an index that measures the performance of '
                               'U.S.-based companies based on their fundamental size and weight.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'FVAL',
                'description': 'Fidelity Value Factor ETF',
                'remarks':     'Stocks in Fidelity U.S. Value Factor Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'SCHB',
                'description': 'Schwab U.S. Broad Market ETF',
                'remarks':     'Seeks to track the Dow Jones U.S. Broad Stock Market Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'SCHK',
                'description': 'Schwab 1000 Index ETF',
                'remarks':     '',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'SWTSX',
                'description': 'Schwab Total Stock Market Index',
                'remarks':     'Seeks to track the total return of the entire U.S. stock market.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'USMV',
                'description': 'iShares MSCI USA Min Vol Factor ETF',
                'remarks':     'Seeks to track the MSCI USA Minimum Volatility (USD) Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'UTF',
                'description': 'Cohen & Steers Infrastructure Fund',
                'remarks':     'Total return with emphasis on income.  Utilities, '
                               'railroads, airports, other infrastructure elements.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'VTI',
                'description': 'Vanguard Morningstar Total Stock Market ETF',
                'remarks':     'Seeks to track the CRSP US Total Market Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'FESM',
                'description': 'Fidelity Enhanced Small-Cap Core ETF',
                'remarks':     '',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'IJR',
                'description': 'iShares Core S&P Small-Cap ETF',
                'remarks':     'Seeks to track index of small cap companies.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SCHA',
                'description': 'Schwab US Small-Cap ETF',
                'remarks':     'Seeks to track the Dow Jones US Small-Cap Total Stock Market Index.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SFSNX',
                'description': 'Schwab US Small Company Idx',
                'remarks':     'Seeks to track the RAFI Fundamental High Liquidity US Small Index.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SWSSX',
                'description': 'Schwab Small Cap Index',
                'remarks':     'Seeks to track the Russell 2000 Index.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'FNDA',
                'description': 'Schwab Fundamental U.S. Small Company ETF',
                'remarks':     '',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SLPIX',
                'description': 'Profunds Small Cap Inv',
                'remarks':     'Seeks to track the Russell 2000® Index.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'FSMD',
                'description': 'Fidelity Small-Mid Multifactor ETF',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'IJH',
                'description': 'iShares Core S&P Mod-Cap 400',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'MDPIX',
                'description': 'Profunds Mid-Cap Inv',
                'remarks':     'Seeks to track the S&P MidCap 400.',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'MDY',
                'description': 'State Street SPDR S&P Midcap 400 ETF Trust',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'SCHM',
                'description': 'Schwab US Mid-Cap ETF',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'SWMCX',
                'description': 'Schwab US Mid-Cap Index',
                'remarks':     'Seeks to track the Russell Midcap Index',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'VO',
                'description': 'Vanugard Morningstar Mid-Cap ETF',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'FELC',
                'description': 'Fidelity Enhanced Large Cap Core ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'FNDX',
                'description': 'Schwab Fundamental U.S. Large Company ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'MGC',
                'description': 'Vanguard Morningstar Mega Cap ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'SCHX',
                'description': 'Schwab U.S. Large-Cap ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'SFLNX',
                'description': 'Schwab Fundamental U.S. Large Company Index',
                'remarks':     'Seeks to track the RAFI Fundamental High Liquidity US Large Index.',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'VV',
                'description': 'Vanguard Morningstar Large-Cap ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'DIA',
                'description': 'State Street SPDR Dow Jones Industrial Average ETF Trust',
                'remarks':     'Seeks to track the DJIA.',
                'category':    'Index::DJIA'
            },
            {
                'symbol':      'EDOW',
                'description': 'First Trust Dow 30 Equal Weight ETF',
                'remarks':     'Seeks to track the DJIA Equal Weight Index.',
                'category':    'Index::DJIA'
            },
            {
                'symbol':      'IYY',
                'description': 'iShares Dow Jones U.S. ETF',
                'remarks':     'Seeks to track the Dow Jones U.S. Index.',
                'category':    'Index::DJIA'
            },
            {
                'symbol':      'ONEQ',
                'description': 'Fidelity NASDAQ Composite Index ETF',
                'remarks':     'Seeks to track the Nasdaq Composite Index.',
                'category':    'Index::NASDAQ'
            },
            {
                'symbol':      'QQQ',
                'description': 'Invesco QQQ Trust',
                'remarks':     'Seeks to track the Nasdaq-100 index.',
                'category':    'Index::NASDAQ 100'
            },
            {
                'symbol':      'QQQM',
                'description': 'Invesco Nasdaq 100 ETF',
                'remarks':     'Seeks to track the Nasdaq-100 index.',
                'category':    'Index::NASDAQ 100'
            },
            {
                'symbol':      'FMDE',
                'description': 'Fidelity Enhanced Mid-Cap Core ETF',
                'remarks':     'Seeks capital appreciation.  Invests at least 80% of assets '
                               'in common stocks included in the Russell Midcap Index.',
                'category':    'Index::Russell 2000'
            },
            {
                'symbol':      'VTWO',
                'description': 'Vanguard Russell 2000 ETF',
                'remarks':     'Seeks to track the Russell 2000 Index.',
                'category':    'Index::Russell 2000'
            },
            {
                'symbol':      'OEF',
                'description': 'iShares S&P 100 ETF',
                'remarks':     'Seeks to track the S&P 100.',
                'category':    'Index::S&P 100'
            },
            {
                'symbol':      'BLPIX',
                'description': 'ProFunds Bull Fund Investor Class',
                'remarks':     'Seeks to track the S&P 500 Index.',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'IVV',
                'description': 'iShares Core S&P 500 ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'RSP',
                'description': 'Invesco S&P 500 Equal Weight ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'RSPA',
                'description': 'Invesco S&P 500 Equal Weight Inc ETF',
                'remarks':     'Some options.  Need to research.',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'SPY',
                'description': 'State Street SPDR S&P 500 ETF Trust',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'SPYM',
                'description': 'State Street SPDR Portfolio S&P 500 ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'SWPPX',
                'description': 'Schwab S&P 500 Index',
                'remarks':     'Seeks to track S&P 500 Index.',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'VOO',
                'description': 'Vanguard S&P 500 ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'SNXFX',
                'description': 'Schwab 1000 Index',
                'remarks':     'Seeks to track the Schwab 1000 Index.',
                'category':    'Index::Schwab 1000'
            },
            {
                'symbol':      'FSLBX',
                'description': 'Fidelity Select Biotechnology Portfolio',
                'remarks':     'Seeks capital appreciation.',
                'category':    'Sector::Biotechnology'
            },
            {
                'symbol':      'FBIOX',
                'description': 'Fidelity Select Brokerage and Investment Management',
                'remarks':     '',
                'category':    'Sector::Brokerage and Investment Services'
            },
            {
                'symbol':      'FCOM',
                'description': 'Fidelity MSCI Communication Services Index ETF',
                'remarks':     '',
                'category':    'Sector::Communication Services'
            },
            {
                'symbol':      'XLC',
                'description': 'State Street Com Svc Sel SPDR ETF',
                'remarks':     '',
                'category':    'Sector::Communication Services'
            },
            {
                'symbol':      'FDIS',
                'description': 'Fidelity MSCI Consumer Discretionary Index ETF',
                'remarks':     'Seeks to track the MSCI USA IMI Consumer Discretionary 25/50 Index.',
                'category':    'Sector::Consumer Discretionary'
            },
            {
                'symbol':      'VCR',
                'description': 'Vanguard Consumer Discretionary ETF',
                'remarks':     '',
                'category':    'Sector::Consumer Discretionary'
            },
            {
                'symbol':      'FSTA',
                'description': 'Fidelity MSCI Consumer Staples Index ETF',
                'remarks':     '',
                'category':    'Sector::Consumer Staples'
            },
            {
                'symbol':      'VDC',
                'description': 'Vanguard Consumer Staples ETF',
                'remarks':     'l',
                'category':    'Sector::Consumer Staples'
            },
            {
                'symbol':      'FDEM',
                'description': 'Fidelity Emerging Markets Multifactor ETF',
                'remarks':     '',
                'category':    'Sector::Emerging Markets'
            },
            {
                'symbol':      'FNDE',
                'description': 'Schwab Fundamental Emerging Markets Equity ETF',
                'remarks':     '',
                'category':    'Sector::Emerging Markets'
            },
            {
                'symbol':      'SCHE',
                'description': 'Schwab Emerging Markets Equity ETF',
                'remarks':     '',
                'category':    'Sector::Emerging Markets'
            },
            {
                'symbol':      'SFENX',
                'description': 'Schwab Fundamental Emerging Markets Eq Idx',
                'remarks':     'Seeks to track the RAFI Fundamental High Liquidity Emerging Markets Index.',
                'category':    'Sector::Emerging Markets'
            },
            {
                'symbol':      'BGR',
                'description': 'BlackRock Energy & Resources',
                'remarks':     'Seeks total return and income through a combination of current income and long-term capital appreciation.',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'EPD',
                'description': 'Enterprise Products Partners L.P.',
                'remarks':     'Provides midstream energy services to producers and consumers of natural gas, natural gas liquids (NGLs), crude oil, petrochemicals, and refined products.',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'FENY',
                'description': 'Fidelity MSCI Energy Index ETF',
                'remarks':     '',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'FRNW',
                'description': 'Fidelity Clean Energy ETF',
                'remarks':     '',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'IXC',
                'description': 'iShares Global Energy ETF',
                'remarks':     '',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'VDE',
                'description': 'Vanguard Energy ETF',
                'remarks':     '',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'XLE',
                'description': 'State Street Energy Select Sector ETF',
                'remarks':     'Seeks to track the Energy Select Sector Index (the “Index”).',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'BNS',
                'description': 'Bank of Nova Scotia',
                'remarks':     'Provides banking products in Canada, the United States, and other countries.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'BRK-B',
                'description': 'Berkshire Hathaway, Inc.',
                'remarks':     'Engages in the insurance, freight rail transportation, and utility businesses.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'FIDSX',
                'description': 'Fidelity Select Financials Portfolio',
                'remarks':     'Investing primarily in companies that provide financial services to consumers and industry.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'FNCL',
                'description': 'Fidelity MSCI Financials Index ETF',
                'remarks':     'Seeks to track the MSCI USA IMI Financials 25/50 Index.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'RSPF',
                'description': 'Invesco S&P 500 Equal Weight Financials ETF',
                'remarks':     'Seeks to track the S&P 500 Equal Weight Financials Index.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'VFH',
                'description': 'Vanguard Financials ETF',
                'remarks':     'Seeks to track the MSCI US Investable Market '
                               'Index(IMI)/Financials 25/50.',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'XLF',
                'description': 'State Street Financial Sle Sec SPDR ETF',
                'remarks':     'Seeks to track the Financial Select Sector Index (am not aware '
                               'of this index--may be proprietary).',
                'category':    'Sector::Financial'
            },
            {
                'symbol':      'FHLC',
                'description': 'Fidelity MSCI Health Care Index ETF',
                'remarks':     'Seeks to track the MSCI USA IMI Health Care 25/50 Index.',
                'category':    'Sector::Health Care'
            },
            {
                'symbol':      'VHT',
                'description': 'Vanguard Health Care ETF',
                'remarks':     'Seeks to track the MSCI US Investable Market Index '
                               '(IMI)/HealthCare 25/50.',
                'category':    'Sector::Health Care'
            },
            {
                'symbol':      'ITB',
                'description': 'iShares US Home Construction ETF',
                'remarks':     '',
                'category':    'Sector::Home Construction'
            },
            {
                'symbol':      'MTH',
                'description': 'Meritage Homes Corporation',
                'remarks':     'Designs and builds single-family attached and detached homes in the United States.',
                'category':    'Sector::Home Construction'
            },
            {
                'symbol':      'FIDU',
                'description': 'Fidelity MSCI Industrials Index ETF',
                'remarks':     '',
                'category':    'Sector::Industrials'
            },
            {
                'symbol':      'VIS',
                'description': 'Vanguard Industrials ETF',
                'remarks':     '',
                'category':    'Sector::Industrials'
            },
            {
                'symbol':      'XLI',
                'description': 'State Street Industrial Select Sector SPDR ETF',
                'remarks':     '',
                'category':    'Sector::Industrials'
            },
            {
                'symbol':      'FTEC',
                'description': 'Fidelity MSCI Information Technology Index ETF',
                'remarks':     '',
                'category':    'Sector::Information Technology'
            },
            {
                'symbol':      'IAK',
                'description': 'iShares U.S. Insurance ETF',
                'remarks':     'Seeks to track the Dow Jones U.S. Select Insurance Index.',
                'category':    'Sector::Insurance'
            },
            {
                'symbol':      'KIE',
                'description': 'SPDR S&P Insurance ETF',
                'remarks':     'Seeks to track the S&P Insurance Select Industry Index.',
                'category':    'Sector::Insurance'
            },
            {
                'symbol':      'KBWP',
                'description': 'Invesco KBW Property & Casualty Insurance ETF',
                'remarks':     'Seeks to track the KBW Nasdaq Property & Casualty Index.',
                'category':    'Sector::Insurance'
            },
            {
                'symbol':      'FSPCX',
                'description': 'Fidelity Select Insurance',
                'remarks':     'Investing primarily in companies engaged in underwriting, reinsuring, selling, distributing, or placing of property and casualty, life, or health insurance.',
                'category':    'Sector::Insurance'
            },
            {
                'symbol':      'FENI',
                'description': 'Fidelity Enhanced International ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'FNDC',
                'description': 'Schwab Fundamental International Small Equity ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'FNDF',
                'description': 'Schwab Fundamental International Equity ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'IDV',
                'description': 'iShares International Select Dividend ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SCHC',
                'description': 'Schwab International Small-Cap Equity ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SCHF',
                'description': 'Schwab International Equity ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SCHY',
                'description': 'Schwab International Dividend Equity ETF',
                'remarks':     '',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SFILX',
                'description': 'Schwab Fundamental Intl Sm Eq Idx',
                'remarks':     'Seeks to track the RAFI Fundamental High Liquidity Developed ex US Small Index.',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SFNNX',
                'description': 'Schwab Fundamental International Equity Index Fund',
                'remarks':     'Seeks to track the RAFI Fundamental High Liquidity Developed ex US Large Index.',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SICNX',
                'description': 'Schwab International Core Equity',
                'remarks':     'Seeks long-term capital growth.',
                'category':    'Sector::International'
            },
            {
                'symbol':      'SWISX',
                'description': 'Schwab International Index',
                'remarks':     'Seeks to track the MSCI EAFE Index.',
                'category':    'Sector::International'
            },
            {
                'symbol':      'FMAT',
                'description': 'Fidelity MSCI Materials Index ETF',
                'remarks':     '',
                'category':    'Sector::Materials'
            },
            {
                'symbol':      'VAW',
                'description': 'Vanguard Materials ETF',
                'remarks':     '',
                'category':    'Sector::Materials'
            },
            {
                'symbol':      'NLY',
                'description': 'Annaly Capital Management, Inc.',
                'remarks':     'Eengages in the residential mortgage finance business.',
                'category':    'Sector::Home Mortgage'
            },
            {
                'symbol':      'FTXH',
                'description': 'First Trust NASDAQ Pharmaceuticals ETF',
                'remarks':     'Seeks to track the Nasdaq US Smart Pharmaceuticals Index.',
                'category':    'Sector::Pharmaceuticals'
            },
            {
                'symbol':      'GLD',
                'description': 'SPDR Gold Shares',
                'remarks':     '',
                'category':    'Sector::Precious Metals'
            },
            {
                'symbol':      'FREL',
                'description': 'Fidelity MSCI Real Estate Index ETF',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'INDS',
                'description': 'Pacer Benchmark Industrial Real Estate Sector ETF',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'IYR',
                'description': 'iShares US Real Estate ETF',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'PPTY',
                'description': 'Vident US Diversified Real Estate ETF',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'PSR',
                'description': 'Invesco Active U.S. Real Estate Fund',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'VNQ',
                'description': 'Vanguard Real Estate ETF',
                'remarks':     '',
                'category':    'Sector::Real Estate'
            },
            {
                'symbol':      'BBRE',
                'description': 'Jpmorgan Betabuilders MSCI REIT ETF',
                'remarks':     '',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'EPR',
                'description': 'EPR Properties REIT',
                'remarks':     'Specializes in select enduring experiential properties in the real estate industry.',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'FRI',
                'description': 'First Trust S&P REIT Index Fund',
                'remarks':     '',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'ICF',
                'description': 'iShares Select U.S. REIT ETF',
                'remarks':     '',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'MPT',
                'description': 'Medical Properties Trust, Inc. REIT',
                'remarks':     'Acquires and develops net-leased hospital facilities.',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'SCHH',
                'description': 'Schwab U.S. REIT ETF',
                'remarks':     '',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'VNO',
                'description': 'Vornado Realty Trust REIT',
                'remarks':     'Real estate investment trust with a 26 million square-foot portfolio of premier New York City office, retail and multifamily assets.',
                'category':    'Sector::REIT'
            },
            {
                'symbol':      'FSELX',
                'description': 'Fidelity Select Semiconductors Portfolio',
                'remarks':     'Seeks capital appreciation.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'FTXL',
                'description': 'First Trust NASDAQ Semiconductor ETF',
                'remarks':     'Seeks to track Nasdaq US Smart Semiconductor Index.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'SMH',
                'description': 'VanEck Semiconductor ETF',
                'remarks':     'Seeks to track MVIS US Listed Semiconductor 25 Index.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'SOXX',
                'description': 'iShares Semiconductor ETF',
                'remarks':     'Seeks to track NYSE Semiconductor Index composed of U.S. '
                               'equities in the semiconductor sector.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'SOXQ',
                'description': 'Invesco PHLX Semiconductor ETF',
                'remarks':     'Seeks to track the PHLX Semiconductor Index.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'TXN',
                'description': 'Texas Instruments Inc.',
                'remarks':     'Designs, manufactures, and sells semiconductors to electronics designers and manufacturers.',
                'category':    'Sector::Semiconductors'
            },
            {
                'symbol':      'XSW',
                'description': 'State Street SPDR S&P Software & Services ETF',
                'remarks':     'Seeks to track performance of the S&P Software & '
                               'Services Select Industry Index.',
                'category':    'Sector::Software and Services'
            },
            {
                'symbol':      'IGV',
                'description': 'iShares Expanded Tech-Software Sector ETF',
                'remarks':     'Seeks to track the S&P North American Expanded '
                               'Technology Software Index.',
                'category':    'Sector::Software and Services'
            },
            {
                'symbol':      'FDTX',
                'description': 'Fidelity Disruptive Technology ETF',
                'remarks':     '',
                'category':    'Sector::Technology'
            },
            {
                'symbol':      'IYW',
                'description': 'iShares U.S. Technology ETF',
                'remarks':     '',
                'category':    'Sector::Technology'
            },
            {
                'symbol':      'MSI',
                'description': 'Motorola Solutions Inc.',
                'remarks':     '',
                'category':    'Sector::Technology'
            },
            {
                'symbol':      'RSPT',
                'description': 'Invesco S&P 500 Equal Weight Technology ETF',
                'remarks':     '',
                'category':    'Sector::Technology'
            },
            {
                'symbol':      'FUTY',
                'description': 'Fidelity MSCI Utilities Index ETF',
                'remarks':     'Seeks to match MSCI USA IMI Utilities Index.',
                'category':    'Sector::Utilities'
            },
            {
                'symbol':      'IDU',
                'description': 'iShares U.S. Utilities ETF',
                'remarks':     'Seeks to track Russell 1000 Utilities RIC 22.5/45 Index.',
                'category':    'Sector::Utilities'
            },
            {
                'symbol':      'VPU',
                'description': 'Vanguard Utilities ETF',
                'remarks':     'Seeks to match MSCI US Investable Market Index Utilities 25/50 index.',
                'category':    'Sector::Utilities'
            },
            {
                'symbol':      'VTV',
                'description': 'Vanguard Morningstar Value ETF',
                'remarks':     '',
                'category':    'Value::General'
            },
            {
                'symbol':      'FBCV',
                'description': 'Fidelity Blue Chip Value ETF',
                'remarks':     '',
                'category':    'Value::Blue Chip'
            },
            {
                'symbol':      'IWD',
                'description': 'iShares Russell 1000 Value ETF',
                'remarks':     '',
                'category':    'Value::Russell 1000'
            },
            {
                'symbol':      'IWN',
                'description': 'iShares Russell 2000 Value ETF',
                'remarks':     '',
                'category':    'Value::Russell 2000'
            },
            {
                'symbol':      'LVPIX',
                'description': 'ProFunds Large Cap Value Fund Investor Class',
                'remarks':     'Seeks to track the S&P 500 Value Index.',
                'category':    'Value::S&P 500'
            },
            {
                'symbol':      'VOOV',
                'description': 'Vanguard S&P 500 Value ETF',
                'remarks':     '',
                'category':    'Value::S&P 500'
            },
            {
                'symbol':      'SVPIX',
                'description': 'Profunds Small Cap Value Inv',
                'remarks':     'Seeks to track the S&P SmallCap 600 Value Index.',
                'category':    'Value::Small Cap'
            },
            {
                'symbol':      'VBR',
                'description': 'Vanguard Morningstar Small-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Small Cap'
            },
            {
                'symbol':      'VOE',
                'description': 'Vanguard Morningstar Mid-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Small Cap'
            },
            {
                'symbol':      'MLPIX',
                'description': 'Profunds Mid Cap Value Inv',
                'remarks':     'Seeks to track the S&P MidCap 400 Value Index.',
                'category':    'Value::Mid Cap'
            },
            {
                'symbol':      'FELV',
                'description': 'Fidelity Enhanced Large Cap Value ETF',
                'remarks':     '',
                'category':    'Value::LargeCap'
            },
            {
                'symbol':      'FFLV',
                'description': 'Fidelity Fundamental Large Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large Cap'
            },
            {
                'symbol':      'MGV',
                'description': 'Vanguard Morningstar Mega Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large Cap'
            },
            {
                'symbol':      'SCHV',
                'description': 'Schwab U.S. Large-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large Cap'
            },
            {
                'symbol':      'SWLVX',
                'description': 'Schwab U.S. Large-Cap Value Index',
                'remarks':     'Seeks to track the Russell 1000 Value Index.',
                'category':    'Value::Large Cap'
            }
        ]

# The DJIA list is manually maintained.  The script does not detect if the DJIA
# components change.
djia_stocks =   [
                    {"symbol": "MMM",  "description": "3M Company"},
                    {"symbol": "AXP",  "description": "American Express Company"},
                    {"symbol": "AMGN", "description": "Amgen Inc."},
                    {"symbol": "AMZN", "description": "Amazon.com, Inc."},
                    {"symbol": "AAPL", "description": "Apple Inc."},
                    {"symbol": "BA",   "description": "The Boeing Company"},
                    {"symbol": "CAT",  "description": "Caterpillar Inc."},
                    {"symbol": "CVX",  "description": "Chevron Corporation"},
                    {"symbol": "CSCO", "description": "Cisco Systems, Inc."},
                    {"symbol": "KO",   "description": "The Coca-Cola Company"},
                    {"symbol": "DIS",  "description": "The Walt Disney Company"},
                    {"symbol": "GS",   "description": "The Goldman Sachs Group, Inc."},
                    {"symbol": "HD",   "description": "The Home Depot, Inc."},
                    {"symbol": "HON",  "description": "Honeywell International Inc."},
                    {"symbol": "IBM",  "description": "International Business Machines Corporation"},
                    {"symbol": "JNJ",  "description": "Johnson & Johnson"},
                    {"symbol": "JPM",  "description": "JPMorgan Chase & Co."},
                    {"symbol": "MCD",  "description": "McDonald's Corporation"},
                    {"symbol": "MRK",  "description": "Merck & Co., Inc."},
                    {"symbol": "MSFT", "description": "Microsoft Corporation"},
                    {"symbol": "NKE",  "description": "NIKE, Inc."},
                    {"symbol": "NVDA", "description": "NVIDIA Corporation"},
                    {"symbol": "PG",   "description": "The Procter & Gamble Company"},
                    {"symbol": "CRM",  "description": "Salesforce, Inc."},
                    {"symbol": "SHW",  "description": "The Sherwin-Williams Company"},
                    {"symbol": "TRV",  "description": "The Travelers Companies, Inc."},
                    {"symbol": "UNH",  "description": "UnitedHealth Group Incorporated"},
                    {"symbol": "VZ",   "description": "Verizon Communications Inc."},
                    {"symbol": "V",    "description": "Visa Inc."},
                    {"symbol": "WMT",  "description": "Walmart Inc."}
                ]


# Prints a separator line to the console.
def print_console_separator():
    print("----------")


# Prints an individual stock table row to the console, after augmentation with
# data from Yfinance.
def print_stock_etf_fund_rec_to_console(item):
    print("['ticker']:", item['ticker'].ticker)
    print("['ticker'].info:", item['ticker'].info)
    print("['ticker'].info['shortName']:", item['ticker'].info['shortName'])
    print("['ticker'].info['longName']:", item['ticker'].info['longName'])
    print("['ticker'].info['yield']:", item['ticker'].info['yield'])
    print("['ticker'].info['dividendYield']:", item['ticker'].info['dividendYield'])
    print("['ticker'].info['legalType']:", item['ticker'].info['legalType'])
    print("['ticker'].info['quoteType']:", item['ticker'].info['quoteType'])
    print("Number of history records:", len(item['hist']))
    print("History index used:", item['history_index_used'])
    print(f"Price on {item['date_5y_ago']}: ${item['price_5y_ago']:.4f}")
    print("['current_price']:", item['current_price'])
    print("['app5y']:", item['app5y'])
    print("['app5y_polished_float']:", item['app5y_polished_float'])
    print("['app5y_polished_string']:", item['app5y_polished_string'])
    print("['app1y_polished_float']:", item['app1y_polished_float'])
    print("['app1y_polished_string']:", item['app1y_polished_string'])

    print_console_separator()


# Assigns the record from Yfinance and conditions fields.
def assign_record_from_ticker(ticker, item):
    item['ticker'] = yf.Ticker(ticker)

    # "auto_adjust=False" is required.  Without it, the historical quotes
    # obtained 5 years back are low, and different than charts at Yahoo
    # and Fidelity, leading to larger appreciation statistics.
    # I don't understand the full scope of what adjustment does or why
    # the difference.
    #
    # See https://github.com/ranaroussi/yfinance/issues/2302
    item['hist'] = item['ticker'].history(period="5y", auto_adjust=False)

    item['current_price'] = item['ticker'].fast_info["last_price"]

    #For reasons I don't understand, some of the initial records in the history
    #have NaN for the closing price.  This applies even for valid trading days.
    #So, go to the first record, if any, that is not NaN.
    #
    #Initially assign item['five_years_ago'].  Would have been previous
    #behavior with no elements.
    item['five_years_ago'] = item['hist'].iloc[0]
    #
    item['history_index_used'] = None
    i = 0
    while True:
        if i < len(item['hist']):
            # Index in bounds, can try to use the element.
            item['five_years_ago'] = item['hist'].iloc[i]
            if not math.isnan(item['five_years_ago']["Close"]):
                #This is success.  Set the values and return.
                item['price_5y_ago'] = item['five_years_ago']["Close"]
                #print("*****")
                #print(item['price_5y_ago'])
                item['date_5y_ago'] = item['hist'].index[i].strftime("%Y-%m-%d")
                item['history_index_used'] = i
                break
            else:
                #Next.
                i += 1
        else:
            # Index blown.  Corrupt the fields and and let the errors cause
            # trouble downstream.
            item['price_5y_ago'] = None
            item['date_5y_ago'] = None
            break

    if "shortName" not in item['ticker'].info:
        item['ticker'].info['shortName'] = ""

    if "longName" not in item['ticker'].info:
        item['ticker'].info['longName'] = ""

    if "yield" not in item['ticker'].info:
        item['ticker'].info['yield'] = 0.0

    if "dividendYield" not in item['ticker'].info:
        item['ticker'].info['dividendYield'] = 0.0

    if "legalType" not in item['ticker'].info:
        item['ticker'].info['legalType'] = ""

    item['app5y'] = item['current_price']/item['price_5y_ago'] - 1.0

    # Calculate the 5Y price appreciation data that will be
    # used for HTML.  If anything is NaN, just count the returns as 0.
    if math.isnan(item['current_price']) or math.isnan(item['price_5y_ago']):
        #In this case, the 5y appreciation is 0.
        item['app5y_polished_float'] = 0.0
        item['app5y_polished_string'] = "Could not be calculated"
        item['app1y_polished_float'] = 0.0
        item['app1y_polished_string'] = "0.0%"
    else:
        item['app5y_polished_float'] = item['current_price'] / item['price_5y_ago']
        item['app5y_polished_string'] = f"{round((item['app5y_polished_float'] - 1) * 100, 2):.2f}%"
        item['app1y_polished_float'] = item['app5y_polished_float'] ** 0.2 - 1.0
        item['app1y_polished_string'] = f"{round(item['app1y_polished_float'] * 100, 2):.2f}%"

    # Calculate the dividend_yield.  There are two fields returned by Yfinance, yield and
    # dividendYield.  yield is in absolute units, but dividendYield is in percentage.
    # For some stocks, one or the other is 0.  Take the larger of the two.  dividendYield
    # will be in absolute units.
    if math.isnan(item['ticker'].info['yield']):
        item['dividendYield'] = 0.0
    else:
        item['dividendYield'] = item['ticker'].info['yield']

    if math.isnan(item['ticker'].info['dividendYield']):
        pass #Do nothing--can't use the value.
    else:
        if (item['ticker'].info['dividendYield'] / 100.0) > item['dividendYield']:
            #dividendYield is larger--use that.
            item['dividendYield'] = item['ticker'].info['dividendYield'] / 100.0
        else:
            pass #Do nothing--yield is bigger.

    # Calculate the total annual yield sort key.
    item['total_annual_yield_sort_key_float'] = item['dividendYield'] + item['app1y_polished_float']
    item['total_annual_yield_sort_key_string'] = f"{round(item['total_annual_yield_sort_key_float'] * 100, 2):.2f}%"
    #print(item['total_annual_yield_sort_key_string'])

    #break

# Writes the standard start of the HTML file.
def write_html_preamble(in_f, in_title, in_date_time_string):
    in_f.write("<!DOCTYPE html>\n")
    in_f.write("<html>\n")
    in_f.write("  <head>\n")
    in_f.write("    <title>" + in_title + " (" + in_date_time_string + ")</title>\n")
    in_f.write("  </head>\n")

# Writes the standard end of the HTML file.
def write_html_postamble(in_f):
    in_f.write("</html>\n")

# Writes the standard start of the sorted returns table.
def write_return_table_preamble(in_f, in_table, in_title, in_date_time_string, in_disclaimer_html):
    bg_color = "lightgreen"

    in_f.write("<table border=\"1\" align=\"center\">\n")
    in_f.write("<tr align=\"center\">\n")
    in_f.write("<td colspan=\"9\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write(in_title + "\n")
    in_f.write("</b>\n")
    in_f.write("<br><br>\n")
    in_f.write("Generated at " + in_date_time_string + ".\n")
    in_f.write("<br><br>\n")
    in_f.write(in_disclaimer_html + "\n")
    in_f.write("</td>\n")
    in_f.write("</tr>\n")

    write_return_table_toc(in_f, in_table)

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Number\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Symbol\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Description\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Price\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("5 Year App.\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("1 Year App. (5th Root of 5 Year App.)\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Annual Dividend and Other Yield\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Total<br>Annual Return\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Remarks\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

# Writes a standard returns table row.
def write_return_table_row(in_f, in_item, in_human_number, in_n_items):
    if in_item['total_annual_yield_sort_key_float'] >= 0.12:
        bg_color = "lightgreen"
    elif in_item['total_annual_yield_sort_key_float'] >= 0.10:
        bg_color = "lightblue"
    elif in_item['total_annual_yield_sort_key_float'] >= 0.05:
        bg_color = "lightgray"
    elif in_item['total_annual_yield_sort_key_float'] >= 0.0:
        bg_color = "lightpink"
    else:
        bg_color = "lightcoral"

    in_f.write("<tr>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(str(in_human_number) + " / " + str(in_n_items) + "\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"<p id=\"rt_{in_item['ticker'].ticker}\">{in_item['ticker'].ticker}</p>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    if len(in_item['ticker'].info['longName']) > 0:
        in_f.write(f"{in_item['ticker'].info['longName']}\n")
    elif len(in_item['ticker'].info['shortName']) > 0:
        in_f.write(f"{in_item['ticker'].info['shortName']}\n")
    else:
        in_f.write("Unknown")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"${in_item['current_price']:.2f}\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(in_item['app5y_polished_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(in_item['app1y_polished_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"{round(in_item['dividendYield'] * 100, 2):.2f}" + "%\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(in_item['total_annual_yield_sort_key_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<i>quoteType:</i>&nbsp;" + html.escape(in_item['ticker'].info['quoteType'], quote=True) + "\n")
    in_f.write("<br>\n")
    in_f.write("<i>Price 5 years ago:</i>&nbsp;" + html.escape(f"{round(in_item['price_5y_ago'], 4):.4f}", quote=True)
               + " on " + html.escape(str(in_item['date_5y_ago']), quote=True) + "\n")
    in_f.write("<br>\n")

    if "fundFamily" in in_item['ticker'].info:
        in_f.write("<i>fundFamily:</i>&nbsp;" + html.escape(in_item['ticker'].info['fundFamily'], quote=True) + "\n")
        in_f.write("<br>\n")

    if "sector" in in_item['ticker'].info:
        in_f.write("<i>sector:</i>&nbsp;" + html.escape(in_item['ticker'].info['sector'], quote=True) + "\n")
        in_f.write("<br>\n")

    in_f.write("<i>category:</i>&nbsp;" + html.escape(in_item['category'], quote=True) + "\n")
    in_f.write("<br>\n")
    if "longBusinessSummary" in in_item['ticker'].info:
        temp = str(in_item['ticker'].info['longBusinessSummary'])
    else:
        temp = "Not available."
    temp = temp.encode("ascii", errors="ignore").decode("ascii")
    in_f.write("<i>longBusinessSummary:</i>&nbsp;" + html.escape(temp, quote=True) + "\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

# Writes the cell at top of the returns table giving bookmarks to all the tickers.
# I've found that having the navigation is helpful.
def write_return_table_toc(in_f, in_table):
    bg_color = "lightgreen"

    #Iterate through the table, collecting the tickers, total return, and item number.
    number_of_tickers = len(in_table)
    toc_list = []
    human_item_no = 1
    for stock in in_table:
        record_to_append = {
                              "ticker" : stock['ticker'].ticker,
                              "total_ret_string" : stock['total_annual_yield_sort_key_string'],
                              "item_number" : human_item_no
                           }
        toc_list.append(copy.deepcopy(record_to_append))
        human_item_no += 1

    #Sort the list.  Defaults are fine.
    toc_list.sort(key=lambda x: x['ticker'])

    #Emit the links.
    in_f.write("<tr>\n")
    in_f.write("<td colspan=\"9\" align=\"center\" style=\"background-color: " + bg_color + ";\">\n")

    in_f.write("<b>Links, with total annual return:</b>&nbsp;\n")

    first = True
    for item in toc_list:
        if not first:
            in_f.write(", \n")
        #Note: Item number currently not used--it made the list of links too busy.
        #in_f.write(f"<a href=\"#rt_{item['ticker']}\">{item['ticker']}</a>&nbsp;({item['total_ret_string']}, {item['item_number']}/{number_of_tickers})")
        in_f.write(f"<a href=\"#rt_{item['ticker']}\">{item['ticker']}</a>&nbsp;({item['total_ret_string']})")
        first = False

    in_f.write("</td>\n")
    in_f.write("</tr>\n")

# Writes the end of the standard returns table.
def write_return_table_postamble(in_f):
    in_f.write("</table>\n")

# Writes the start of the Dogs of the Dow table.
def write_dotd_table_preamble(in_f, in_title, in_date_time_string, in_disclaimer_html):
    bg_color = "lightgreen"

    in_f.write("<table border=\"1\" align=\"center\">\n")
    in_f.write("<tr align=\"center\">\n")

    in_f.write("<td colspan=\"5\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write(in_title + "\n")
    in_f.write("</b>\n")
    in_f.write("<br><br>\n")
    in_f.write("Generated at " + in_date_time_string + ".\n")
    in_f.write("<br><br>\n")
    in_f.write(in_disclaimer_html + "\n")
    in_f.write("</td>\n")
    in_f.write("</tr>\n")

    in_f.write("<tr>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Number\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Symbol\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Description\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Price\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write("<b>\n")
    in_f.write("Dividend Yield\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

# Writes a row in the Dogs of the Dow table.
def write_dotd_table_row(in_f, in_item, in_human_index):
    if in_human_index <= 5:
        bg_color = "lightgreen"
    elif in_human_index <= 10:
        bg_color = "lightblue"
    else:
        bg_color = "lightgray"

    in_f.write("<tr>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"{in_human_index}\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"{in_item['ticker'].ticker}\n")
    in_f.write("</td>\n")

    in_f.write("<td style=\"background-color: " + bg_color + ";\">\n")
    if len(in_item['ticker'].info['longName']) > 0:
        in_f.write(f"{in_item['ticker'].info['longName']}\n")
    elif len(in_item['ticker'].info['shortName']) > 0:
        in_f.write(f"{in_item['ticker'].info['shortName']}\n")
    else:
        in_f.write("Unknown")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"${in_item['current_price']:.2f}\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\" style=\"background-color: " + bg_color + ";\">\n")
    in_f.write(f"{round(in_item['dividendYield'] * 100, 2):.2f}" + "%\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

# Writes the standard end of the Dogs of the Dow table.
def write_dotd_table_postamble(in_f):
    in_f.write("</table>\n")


# =====================================================================================
# Set the disclaimer.
disclaimer_html = ('This output was produced by a Python script, '
'<i>20261217_stock_etf_suitability_analysis.py</i>, provided under '
'<a href=\"https://unlicense.org/\">The Unlicense</a>.  The script that '
'created this output is provided '
'&quot;AS IS&quot;, without warranty of any kind. This output '
'does not constitute investment advice, and may contain errors.')

# Obtain a single date-time string.  That way, the date/time emitted everywhere is the
# same.
now = datetime.datetime.now()
date_time_string = now.strftime("%Y-%m-%d %H:%M:%S")
print("Date/time string obtained: ", date_time_string)
print_console_separator()

# Populate the potential investment entries from Yahoo Finance, and print what is
# obtained to the console.
for stock in stocks_etfs_funds:
    assign_record_from_ticker(stock['symbol'], stock)
    print_stock_etf_fund_rec_to_console(stock)

# Sort the list of potential investments.
stocks_etfs_funds.sort(key=lambda x: x['total_annual_yield_sort_key_float'], reverse=True)

# Populate the DJIA Components from Yahoo finance, and print what is obtained to the
# console.
for stock in djia_stocks:
    assign_record_from_ticker(stock['symbol'], stock)
    print_stock_etf_fund_rec_to_console(stock)

# Sort by dividend yield.  The stock price is already built into this, as the yield is
# a percentage rather than an absolute dollar amount per share.
djia_stocks.sort(key=lambda x: x['dividendYield'], reverse=True)

#Open up an HTML file to output data to.
with open("stock_etf_fund_data.html", "w", encoding="ascii") as file:
    write_html_preamble(file, "Stock/ETF/Fund Total Return Analysis, and Dogs of the Dow Analysis", date_time_string)
    write_return_table_preamble(file, stocks_etfs_funds,"Total Annual Return (Sorted Descending)", date_time_string, disclaimer_html)
    human_index = 1
    for stock in stocks_etfs_funds:
        write_return_table_row(file, stock, human_index, len(stocks_etfs_funds))
        human_index += 1
    write_return_table_postamble(file)
    file.write("<br><br>\n")
    write_dotd_table_preamble(file, "DJIA Stocks Sorted by Dividend Yield", date_time_string, disclaimer_html)
    human_index = 1
    for stock in djia_stocks:
        write_dotd_table_row(file, stock, human_index)
        human_index += 1
    write_dotd_table_postamble(file)
    write_html_postamble(file)
