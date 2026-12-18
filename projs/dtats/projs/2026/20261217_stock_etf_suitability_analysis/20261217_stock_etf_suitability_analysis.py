# --------------------------------------------------------------------------------------------------
# 20261217 (December 17, 2026) Stock and ETF Suitability Analysis
#
# This script uses Yfinance to examine the metrics of a canned group of stocks and ETFs
# to determine which ones might be the most suitable for inclusion or
# heavier weighting in Dave Ashley's portfolio (*).  The list to be considered is
# embedded in the script.  The script also determines which stocks from the DJIA
# components are likely to be (**) the Dogs of the Dow, based on the past 12 months of
# dividend data and current stock price.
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
#
# --------------------------------------------------------------------------------------------------
# NOTES:
# (*)     : My (Dave Ashley's) naive assessment is that the rate of return for the
#           past 5 years might be a reasonable indication of probable future
#           performance.  The underlying assumptions may be flawed, and this script
#           and the methodology are not investment advice.
# (**)    : The algorithm employed is back-of-the-napkin and might not represent the
#           correct Dogs of the Dow selection criteria.  This script and the methodology
#           are not investment advice.
# --------------------------------------------------------------------------------------------------
import yfinance as yf
import math

stocks_etfs_funds =  \
        [
            {
                'symbol':      'NOBL',
                'description': 'Proshares S&P 500 Dividend Aristocrats ETF',
                'remarks':     'S&P 500 stocks with dividend growth.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'DGRO',
                'description': 'iShares Core Dividend Growth ETF',
                'remarks':     'U.S. equities with dividend growth.',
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
                'symbol':      'FDVV',
                'description': 'Fidelity High Dividend ETF',
                'remarks':     'Seeks to match Fidelity High Dividend Index.',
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
                'symbol':      'DON',
                'description': 'Wisdomtree US Midcap Dividend Fund',
                'remarks':     'Seeks to track the WisdomTree U.S. MidCap Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'FVD',
                'description': 'First Trust Value Line Dividend Index Fund',
                'remarks':     'Seeks to track the Value Line Dividend Index.',
                'category':    'Dividend::Equity'
            },
            {
                'symbol':      'FBND',
                'description': 'Fidelity Total Bond ETF',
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
                'symbol':      'IFLN',
                'description': 'Invesco Bloomberg Enhanced Fallen Angels ETF',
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
                'symbol':      'SCYB',
                'description': 'Schwab High Yield Bond ETF',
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
                'symbol':      'RSPA',
                'description': 'Invesco S&P 500 Equal Weight Income Advantage ETF',
                'remarks':     'Seeks total return through current income and long-term '
                               'growth of capital.  Utilizes equities plus options.',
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
                'symbol':      'UTG',
                'description': 'Reaves Utility Income Closed Fund',
                'remarks':     'Seeks to provide a high level of after-tax income and '
                               'total return consisting primarily of tax-advantaged dividend income '
                               'and capital appreciation.  Mostly preferred stocks in utility '
                               'industry,with some options, both defensive and speculative.',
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
                'symbol':      'FMAG',
                'description': 'Fidelity Magellan ETF',
                'remarks':     'Growth.',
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
                'symbol':      'ILCG',
                'description': 'iShares Morningstar Growth ETF',
                'remarks':     'Seeks to track investment results of the Morningstar USLarge-CapBroad '
                               'Growth Index.',
                'category':    'Growth::General Equity'
            },
            {
                'symbol':      'FBCG',
                'description': 'Fidelity Blue Chip Growth ETF',
                'remarks':     '',
                'category':    'Growth::Blue Chip'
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
                'symbol':      'FFLC',
                'description': 'Fidelity Fundamantal Large Cap Core ETF',
                'remarks':     'Long term growth of capital, large cap equities.',
                'category':    'Growth::Large-Cap'
            },
            {
                'symbol':      'FFLG',
                'description': 'Fidelity Fundamental Large Cap Growth ETF',
                'remarks':     '',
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
                'symbol':      'FMDE',
                'description': 'Fidelity Enhanced Mid-Cap Core ETF',
                'remarks':     'Invests in common stocks from Russell Midcap Index.',
                'category':    'Growth::Russell 2000'
            },
            {
                'symbol':      'IVW',
                'description': 'iShares S&P 500 Growth ETF',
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
                'symbol':      'VTI',
                'description': 'Vanguard Morningstar Total Stock Market ETF',
                'remarks':     'Seeks to track the CRSP US Total Market Index.',
                'category':    'Index::Total Market'
            },
            {
                'symbol':      'FVAL',
                'description': 'Fidelity Value Factor ETF',
                'remarks':     'Stocks in Fidelity U.S. Value Factor Index.',
                'category':    'Index::Total Market'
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
                'symbol':      'VTWO',
                'description': 'Vanguard Russell 2000 ETF',
                'remarks':     'Seeks to track the Russell 2000 Index.',
                'category':    'Index::Russell 2000'
            },
            {
                'symbol':      'FMDE',
                'description': 'Fidelity Enhanced Mid-Cap Core ETF',
                'remarks':     'Seeks capital appreciation.  Invests at least 80% of assets '
                               'in common stocks included in the Russell Midcap Index.',
                'category':    'Index::Russell 2000'
            },
            {
                'symbol':      'OEF',
                'description': 'iShares S&P 100 ETF',
                'remarks':     'Seeks to track the S&P 100.',
                'category':    'Index::S&P 100'
            },
            {
                'symbol':      'IVV',
                'description': 'iShares Core S&P 500 ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'SPY',
                'description': 'State Street SPDR S&P 500 ETF Trust',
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
                'symbol':      'SPYM',
                'description': 'State Street SPDR Portfolio S&P 500 ETF',
                'remarks':     '',
                'category':    'Index::S&P 500'
            },
            {
                'symbol':      'VOO',
                'description': 'Vanguard S&P 500 ETF',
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
                'symbol':      'IJR',
                'description': 'iShares Core S&P Small-Cap ETF',
                'remarks':     'Seeks to track index of small cap companies.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SCHA',
                'description': 'Schwab US Small-Cap ETF',
                'remarks':     'Seeks to track Dow Jones US Small-Cap Total Stock Market Index.',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'FESM',
                'description': 'Fidelity Enhanced Small-Cap Core ETF',
                'remarks':     '',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'FNDA',
                'description': 'Schwab Fundamental U.S. Small Company ETF',
                'remarks':     '',
                'category':    'Index::Small Cap'
            },
            {
                'symbol':      'SCHM',
                'description': 'Schwab US Mid-Cap ETF',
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
                'symbol':      'MDY',
                'description': 'State Street SPDR S&P Midcap 400 ETF Trust',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'VO',
                'description': 'Vanugard Morningstar Mid-Cap ETF',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'FSMD',
                'description': 'Fidelity Small-Mid Multifactor ETF',
                'remarks':     '',
                'category':    'Index::Mid Cap'
            },
            {
                'symbol':      'IJH',
                'description': 'iShares Core S&P Mid-Cap ETF',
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
                'symbol':      'MGC',
                'description': 'Vanguard Morningstar Mega Cap ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'VV',
                'description': 'Vanguard Morningstar Large-Cap ETF',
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
                'symbol':      'SCHX',
                'description': 'Schwab U.S. Large-Cap ETF',
                'remarks':     '',
                'category':    'Index::Large Cap'
            },
            {
                'symbol':      'FSLBX',
                'description': 'Fidelity Select Brokerage and Investment Management',
                'remarks':     '',
                'category':    'Sector::Brokerage and Investment Services'
            },
            {
                'symbol':      'XLC',
                'description': 'State Street Com Svc Sel SPDR ETF',
                'remarks':     '',
                'category':    'Sector::Communication Services'
            },
            {
                'symbol':      'FCOM',
                'description': 'Fidelity MSCI Communication Services Index ETF',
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
                'symbol':      'FENY',
                'description': 'Fidelity MSCI Energy Index ETF',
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
                'symbol':      'FRNW',
                'description': 'Fidelity Clean Energy ETF',
                'remarks':     '',
                'category':    'Sector::Energy'
            },
            {
                'symbol':      'FNCL',
                'description': 'Fidelity MSCI Financials Index ETF',
                'remarks':     'Seeks to track the MSCI USA IMI Financials 25/50 Index.',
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
                'symbol':      'RSPF',
                'description': 'Invesco S&P 500 Equal Weight Financials ETF',
                'remarks':     'Seeks to track the S&P 500 Equal Weight Financials Index.',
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
                'symbol':      'IYR',
                'description': 'iShares US Real Estate ETF',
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
                'symbol':      'INDS',
                'description': 'Pacer Benchmark Industrial Real Estate Sector ETF',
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
                'symbol':      'BBRE',
                'description': 'Jpmorgan Betabuilders MSCI REIT ETF',
                'remarks':     '',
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
                'symbol':      'SCHH',
                'description': 'Schwab U.S. REIT ETF',
                'remarks':     '',
                'category':    'Sector::REIT'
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
                'symbol':      'RSPT',
                'description': 'Invesco S&P 500 Equal Weight Technology ETF',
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
                'symbol':      'FUTY',
                'description': 'Fidelity MSCI Utilities Index ETF',
                'remarks':     'Seeks to match MSCI USA IMI Utilities Index.',
                'category':    'Sector::Utilities'
            },
            {
                'symbol':      'VPU',
                'description': 'Vanguard Utilities ETF',
                'remarks':     'Seeks to match MSCI US Investable Market Index Utilities 25/50 index.',
                'category':    'Sector::Utilities'
            },
            {
                'symbol':      'IDU',
                'description': 'iShares U.S. Utilities ETF',
                'remarks':     'Seeks to track Russell 1000 Utilities RIC 22.5/45 Index.',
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
                'symbol':      'VOOV',
                'description': 'Vanguard S&P 500 Value ETF',
                'remarks':     '',
                'category':    'Value::S&P 500'
            },
            {
                'symbol':      'VBR',
                'description': 'Vanguard Morningstar Small-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Small-Cap'
            },
            {
                'symbol':      'VOE',
                'description': 'Vanguard Morningstar Mid-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Small-Cap'
            },
            {
                'symbol':      'FELV',
                'description': 'Fidelity Enhanced Large Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large-Cap'
            },
            {
                'symbol':      'FFLV',
                'description': 'Fidelity Fundamental Large Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large-Cap'
            },
            {
                'symbol':      'MGV',
                'description': 'Vanguard Morningstar Mega Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large-Cap'
            },
            {
                'symbol':      'SCHV',
                'description': 'Schwab U.S. Large-Cap Value ETF',
                'remarks':     '',
                'category':    'Value::Large-Cap'
            }
        ]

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

def print_stock_etf_fund_rec_to_console(item):
    print(item['ticker'].ticker)
    print(item['ticker'].info)
    print(item['ticker'].info['shortName'])
    print(item['ticker'].info['longName'])
    print(item['ticker'].info['yield'])
    print(item['ticker'].info['dividendYield'])
    print(item['ticker'].info['legalType'])

    print(item['ticker'].info['quoteType'])

    print(f"Price on {item['date_5y_ago']}: ${item['price_5y_ago']:.2f}")
    print(item['five_years_ago'])

    #Note to self: can probably proceed this way and repeat until non-Nan value.
    print(len(item['hist']))
#    print(item['hist'].iloc[1])
#    print(item['hist'].iloc[2])
#    print(item['hist'].iloc[3])

    print(item['current_price'])
    print(item['app5y'])
    print("----------")

def assign_record_from_ticker(ticker, item):
    item['ticker'] = yf.Ticker(ticker)
    item['hist'] = item['ticker'].history(period="5y")

    item['current_price'] = item['ticker'].fast_info["last_price"]

    #For reasons I don't understand, some of the initial records in the history
    #have NaN for the closing price.  This applies even for valid trading days.
    #So, go to the first record, if any, that is not NaN.
    #
    #Initially assign item['five_years_ago'].  Would have been previous
    #behavior with no elements.
    item['five_years_ago'] = item['hist'].iloc[0]
    #
    i = 0
    while True:
        if i < len(item['hist']):
            #Index in bounds, can try to use the element.
            item['five_years_ago'] = item['hist'].iloc[i]
            if not math.isnan(item['five_years_ago']["Close"]):
                #This is success.  Set the values and return.
                item['price_5y_ago'] = item['five_years_ago']["Close"]
                item['date_5y_ago'] = item['hist'].index[i].strftime("%Y-%m-%d")
                break
            else:
                #Next.
                i += 1
        else:
            #Index blown. Just use whatever.
            item['price_5y_ago'] = item['five_years_ago']["Close"]
            item['date_5y_ago'] = item['five_years_ago'].strftime("%Y-%m-%d")
            break

#    item['five_years_ago'] = item['hist'].iloc[0]
#    item['price_5y_ago'] = item['five_years_ago']["Close"]
    #print(item['five_years_ago'])
#    item['date_5y_ago'] = item['hist'].index[0].strftime("%Y-%m-%d")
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

def write_html_preamble(in_f, in_title):
    in_f.write("<!DOCTYPE html>\n")
    in_f.write("<html>\n")
    in_f.write("  <head>\n")
    in_f.write("    <title>" + in_title + "</title>\n")
    in_f.write("  </head>\n")

def write_html_postamble(in_f):
    in_f.write("</html>\n")

def write_return_table_preamble(in_f, in_title):
    in_f.write("<table border=\"1\">\n")
    in_f.write("<tr align=\"center\">\n")
    in_f.write("<td colspan=\"8\">\n")
    in_f.write("<b>\n")
    in_f.write(in_title + "\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")
    in_f.write("</tr>\n")

    in_f.write("<tr>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Symbol\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Description\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Price\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("5-Year Appreciation\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("1-Year Appreciation\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Annual Yield\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Total Annual Return\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("<b>\n")
    in_f.write("Remarks\n")
    in_f.write("</b>\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

def write_return_table_row(in_f, in_item):
    in_f.write("<tr>\n")

    in_f.write("<td>\n")
    in_f.write(f"{in_item['ticker'].ticker}\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    if len(in_item['ticker'].info['longName']) > 0:
        in_f.write(f"{in_item['ticker'].info['longName']}\n")
    elif len(in_item['ticker'].info['shortName']) > 0:
        in_f.write(f"{in_item['ticker'].info['shortName']}\n")
    else:
        in_f.write("Unknown")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\">\n")
    in_f.write(f"${in_item['current_price']:.2f}\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\">\n")
    in_f.write(in_item['app5y_polished_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\">\n")
    in_f.write(in_item['app1y_polished_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\">\n")
    in_f.write(str(round(in_item['dividendYield'] * 100, 2)) + "%\n")
    in_f.write("</td>\n")

    in_f.write("<td align=\"right\">\n")
    in_f.write(in_item['total_annual_yield_sort_key_string'] + "\n")
    in_f.write("</td>\n")

    in_f.write("<td>\n")
    in_f.write("Remarks\n")
    in_f.write("</td>\n")

    in_f.write("</tr>\n")

def write_return_table_postamble(in_f):
    in_f.write("</table>\n")

# =====================================================================================

# More fully populate the items using Yahoo Finance.  Some Entries may still be NaN
# if Yahoo Finance doesn't have them for whatever reason.
for stock in stocks_etfs_funds:
    assign_record_from_ticker(stock['symbol'], stock)
    print_stock_etf_fund_rec_to_console(stock)
    #break

# Calculate the 5Y price appreciation data that will be
# used for HTML.  If anything is NaN, just count the returns as 0.
for stock in stocks_etfs_funds:
    if math.isnan(stock['current_price']) or math.isnan(stock['price_5y_ago']):
        #In this case, the 5y appreciation is 0.
        stock['app5y_polished_float'] = 0.0
        stock['app5y_polished_string'] = "Could not be calculated"
        stock['app1y_polished_float'] = 0.0
        stock['app1y_polished_string'] = "0.0%"
    else:
        stock['app5y_polished_float'] = stock['current_price'] / stock['price_5y_ago']
        stock['app5y_polished_string'] = f"{round((stock['app5y_polished_float'] - 1) * 100, 2)}%"
        stock['app1y_polished_float'] = stock['app5y_polished_float'] ** 0.2 - 1.0
        stock['app1y_polished_string'] = f"{round(stock['app1y_polished_float'] * 100, 2)}%"

    #
    # Calculate the dividend_yield.  There are two fields returned by Yfinance, yield and
    # dividendYield.  yield is in absolute units, but dividendYield is in percentage.
    # For some stocks, one or the other is 0.  Take the larger of the two.  dividendYield
    # will be in absolute units.
    if math.isnan(stock['ticker'].info['yield']):
        stock['dividendYield'] = 0.0
    else:
        stock['dividendYield'] = stock['ticker'].info['yield']

    if math.isnan(stock['ticker'].info['dividendYield']):
        pass #Do nothing--can't use the value.
    else:
        if (stock['ticker'].info['dividendYield'] / 100.0) > stock['dividendYield']:
            #dividendYield is larger--use that.
            stock['dividendYield'] = stock['ticker'].info['dividendYield'] / 100.0
        else:
            pass #Do nothing--yield is bigger.

    # Calculate the total annual yield sort key.
    stock['total_annual_yield_sort_key_float'] = stock['dividendYield'] + stock['app1y_polished_float']
    stock['total_annual_yield_sort_key_string'] = f"{round(stock['total_annual_yield_sort_key_float'] * 100, 2)}%"
    #print(stock['total_annual_yield_sort_key_string'])
    #break

#Sort the list.
stocks_etfs_funds.sort(key=lambda x: x['total_annual_yield_sort_key_float'], reverse=True)

#Open up an HTML file to output data to.
with open("stock_etf_fund_data.html", "w", encoding="ascii") as file:
    write_html_preamble(file, "Stock/ETF/Fund Total Return Analysis, and Dogs of the Dow Analysis")
    write_return_table_preamble(file, "Total Annual Return (Sorted Descending)")

    for stock in stocks_etfs_funds:
        write_return_table_row(file, stock)

    write_return_table_postamble(file)

    write_html_postamble(file)

#     file.write("Hello, world!\n")
#     file.write("This is a second line.")

