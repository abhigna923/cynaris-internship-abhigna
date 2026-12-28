# KPI Framework – NSE Indian Stock Market Analysis (2024)

## 1. Project Overview

This KPI framework evaluates the performance, trading activity, market participation and volatility of companies listed in the Indian stock market during 2024.

**Dataset:** `nse_2024.parquet`

**Dataset size:** 547,291 records and 16 columns.

**Period:** January 2024 – December 2024.

**Business Domain:** Financial Markets – NSE Stock Market Analysis.

## 2. Key Performance Indicators

| No. | KPI | Formula | Owner | Frequency | Target |
|---|---|---|---|---|---|
| 1 | Total Trading Turnover | Sum of turnover | Market Analyst | Daily | Monitor against 20-day average |
| 2 | Average Trading Volume | Total volume / trading records | Trading Analyst | Daily | Maintain or exceed 20-day average |
| 3 | Total Number of Trades | Sum of trades | Trading Analyst | Daily | Monitor against 20-day average |
| 4 | Market Participation | Number of actively traded companies | Market Analyst | Daily | Monitor participation trends |
| 5 | Average Intraday Price Range | Average ((High - Low) / Open) × 100 | Risk Analyst | Daily | Alert when above historical threshold |
| 6 | Average Daily Return | Mean of ((Close - Previous Close) / Previous Close) × 100 | Financial Analyst | Daily | Monitor against historical baseline |
| 7 | Market Volatility | Standard deviation of daily stock returns | Risk Analyst | Monthly | Monitor abnormal volatility |
| 8 | Total Market Turnover | Sum of daily turnover | Finance Analyst | Monthly | Compare with previous month |
| 9 | Positive Return Ratio | Positive-return records / valid return records × 100 | Market Analyst | Monthly | Monitor improvement over baseline |
| 10 | Top 10 Companies' Turnover Share | Top 10 company turnover / total turnover × 100 | Research Analyst | Monthly | Monitor concentration trends |

## 3. Leading vs Lagging Indicators

### Leading Indicators

These indicators provide early signals about market activity and possible changes.

1. Average Trading Volume
2. Total Number of Trades
3. Market Participation
4. Average Intraday Price Range
5. Positive Return Ratio

### Lagging Indicators

These indicators measure outcomes and performance after market activity occurs.

1. Total Trading Turnover
2. Average Daily Return
3. Market Volatility
4. Total Market Turnover
5. Top 10 Companies' Turnover Share

**Note:** Leading indicators are monitoring signals, not guaranteed predictors of future market movements.

## 4. KPI Design Principles

The KPIs follow the SMART framework:

- **Specific:** Each KPI measures a clearly defined market activity or outcome.
- **Measurable:** Each KPI has a mathematical formula.
- **Achievable:** Targets are established using historical market performance.
- **Relevant:** KPIs support market analysis and business decision-making.
- **Time-bound:** KPIs are monitored daily or monthly.

## 5. Existing Dataset KPI Results

| KPI | Observed Value |
|---|---:|
| Total Trading Records | 547,291 |
| Unique Companies | 2,437 |
| Total Turnover | 287,682,500,000,000 |
| Total Trading Volume | 1,163,888,992,841 |
| Total Trades | 9,672,597,415 |
| Average Daily Return | 0.1121% |

## 6. Target Setting Methodology

Market KPIs should not use arbitrary fixed targets.

Targets will be established using historical averages, previous-period comparisons and rolling 20-trading-day benchmarks.

Abnormal volatility and price movements will be monitored using historical thresholds.

## 7. Business Value

This KPI framework helps analysts:

- Monitor overall market activity.
- Identify changes in trading participation.
- Understand stock price movements.
- Detect unusual market volatility.
- Identify companies contributing significantly to market turnover.
- Support data-driven financial market research.

## 8. Conclusion

The KPI framework provides a structured approach to monitoring the Indian stock market using measurable performance indicators. Combining leading and lagging indicators helps analysts understand current trading activity and evaluate historical market performance.