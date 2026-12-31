
from pathlib import Path
import nbformat as nbf

# Create the capstone notebook
notebook = nbf.v4.new_notebook()
cells = []

def markdown(content):
    cells.append(nbf.v4.new_markdown_cell(content))

def code(content):
    cells.append(nbf.v4.new_code_cell(content))


markdown("""# Indian Business Dataset — Data Analysis Capstone

**Project:** NSE Indian Stock Market Analysis (2024)  
**Internship:** Cynaris Solutions — Data Analyst Internship  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Scikit-learn

## 1. Business Problem

The Indian stock market generates large amounts of daily trading data. Analysing this information can help businesses and market analysts understand trading activity, identify high-turnover companies and monitor market trends.

**Business question:**

How can NSE stock market data help identify market trends, trading activity and high-performing companies?

### Objectives
1. Examine trading activity across companies and months.
2. Identify companies with the highest trading turnover and volume.
3. Analyse relationships between trading indicators.
4. Apply statistical analysis and regression.
5. Translate findings into actionable business recommendations.
""")

markdown("""## 2. Import Libraries and Load Dataset

Load the original NSE 2024 Parquet dataset and inspect its structure.
""")

code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

warnings.filterwarnings('ignore')
sns.set_theme(style='whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

DATA_PATH = Path('../dataset/nse_2024.parquet')

df = pd.read_parquet(DATA_PATH)

print('Dataset loaded successfully!')
print('Shape:', df.shape)
display(df.head())
""")

markdown("""## 3. Dataset Overview

The dataset contains daily NSE stock market records for 2024.
""")

code("""print('Dataset dimensions:', df.shape)
print('Number of companies:', df['symbol'].nunique())
print('Number of trading dates:', df['date'].nunique())
print('Date range:', df['date'].min(), 'to', df['date'].max())

print('\\nColumn information:')
df.info()

print('\\nStatistical summary:')
display(df.describe().round(2))
""")

markdown("""## 4. Data Cleaning and Quality Assessment

Check missing values, duplicate records, data types and invalid numerical values. Preserve the original dataset and create a cleaned analysis copy.
""")

code("""data = df.copy()

data['date'] = pd.to_datetime(data['date'])

print('Missing values:')
display(data.isnull().sum().to_frame('Missing Count'))

print('Duplicate rows:', data.duplicated().sum())

numeric_columns = [
    'open', 'high', 'low', 'close',
    'last', 'prev_close', 'volume',
    'turnover', 'trades'
]

print('\\nNegative numerical values:')
display((data[numeric_columns] < 0).sum().to_frame('Negative Count'))

print('\\nInvalid OHLC records:')
invalid_ohlc = (
    (data['high'] < data['low']) |
    (data['high'] < data['open']) |
    (data['high'] < data['close']) |
    (data['low'] > data['open']) |
    (data['low'] > data['close'])
)
print('Invalid OHLC rows:', invalid_ohlc.sum())

data = data.drop_duplicates().copy()

print('\\nCleaned dataset shape:', data.shape)
print('Remaining missing values:', data.isnull().sum().sum())
""")

markdown("""## 5. Feature Engineering

Create additional analytical features to understand stock price movements and trading activity.
""")

code("""data = data.sort_values(['symbol', 'date']).copy()

data['daily_return_pct'] = (
    (data['close'] - data['prev_close']) /
    data['prev_close'].replace(0, np.nan)
) * 100

data['daily_price_range'] = data['high'] - data['low']

data['price_change'] = data['close'] - data['prev_close']

data['return_category'] = np.select(
    [data['daily_return_pct'] > 0,
     data['daily_return_pct'] < 0],
    ['Positive', 'Negative'],
    default='No Change'
)

print('Feature engineering completed.')
display(data[['symbol', 'date', 'close', 'daily_return_pct',
              'daily_price_range', 'return_category']].head())
""")

markdown("""## 6. Exploratory Data Analysis

### 6.1 Monthly Trading Activity
""")

code("""monthly_records = data.groupby('month').size()

display(monthly_records.to_frame('Company-Day Records'))

monthly_records.plot(kind='bar', title='Monthly NSE Trading Records',
                     xlabel='Month', ylabel='Number of Records')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
""")

markdown("""### 6.2 Top 10 Companies by Total Turnover

Turnover represents the total value of shares traded.
""")

code("""top_turnover = (
    data.groupby('symbol')['turnover']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

display(top_turnover.to_frame('Total Turnover'))

top_turnover.sort_values().plot(
    kind='barh',
    title='Top 10 Companies by Total Trading Turnover',
    xlabel='Turnover'
)
plt.tight_layout()
plt.show()
""")

markdown("""### 6.3 Top 10 Companies by Trading Volume
""")

code("""top_volume = (
    data.groupby('symbol')['volume']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

display(top_volume.to_frame('Total Volume'))

top_volume.sort_values().plot(
    kind='barh',
    title='Top 10 Companies by Total Trading Volume',
    xlabel='Shares Traded'
)
plt.tight_layout()
plt.show()
""")

markdown("""### 6.4 Daily Market Activity

Aggregate company-level observations to daily market-level indicators.
""")

code("""daily_market = data.groupby('date').agg(
    total_turnover=('turnover', 'sum'),
    total_volume=('volume', 'sum'),
    total_trades=('trades', 'sum'),
    companies_traded=('symbol', 'nunique')
).reset_index()

display(daily_market.head())

fig, axes = plt.subplots(2, 1, figsize=(13, 9))

axes[0].plot(daily_market['date'], daily_market['total_turnover'])
axes[0].set_title('Daily Total Market Turnover')
axes[0].set_ylabel('Turnover')

axes[1].plot(daily_market['date'], daily_market['total_volume'])
axes[1].set_title('Daily Total Market Trading Volume')
axes[1].set_ylabel('Volume')
axes[1].set_xlabel('Date')

plt.tight_layout()
plt.show()
""")

markdown("""### 6.5 Return Distribution
""")

code("""return_data = data['daily_return_pct'].dropna()

print('Average daily stock return (%):', round(return_data.mean(), 4))
print('Median daily stock return (%):', round(return_data.median(), 4))
print('Return standard deviation (%):', round(return_data.std(), 4))

sns.histplot(return_data.clip(
    lower=return_data.quantile(0.01),
    upper=return_data.quantile(0.99)
), bins=50, kde=True)

plt.title('Distribution of Daily Stock Returns (1st–99th Percentiles)')
plt.xlabel('Daily Return (%)')
plt.tight_layout()
plt.show()
""")

markdown("""## 7. Correlation Analysis

Examine relationships between numerical trading indicators.
""")

code("""correlation_columns = [
    'open', 'high', 'low', 'prev_close',
    'close', 'volume', 'turnover', 'trades'
]

correlation_matrix = data[correlation_columns].corr()

display(correlation_matrix.round(3))

plt.figure(figsize=(11, 8))
sns.heatmap(correlation_matrix, annot=True, fmt='.2f',
            cmap='coolwarm', center=0)
plt.title('Correlation Matrix of NSE Trading Indicators')
plt.tight_layout()
plt.show()
""")

markdown("""## 8. Statistical Hypothesis Testing

### Research question

Did daily market turnover differ between the first and second halves of 2024?

- **Null hypothesis (H0):** The turnover distributions are the same across the two periods.
- **Alternative hypothesis (H1):** The turnover distributions differ.

A Mann–Whitney U test is used to compare the two independent samples. A significance level of 0.05 is applied.
""")

code("""first_half = daily_market.loc[
    daily_market['date'].dt.month <= 6, 'total_turnover'
].dropna()

second_half = daily_market.loc[
    daily_market['date'].dt.month >= 7, 'total_turnover'
].dropna()

u_statistic, p_value = stats.mannwhitneyu(
    first_half, second_half, alternative='two-sided'
)

print('First-half median turnover:', first_half.median())
print('Second-half median turnover:', second_half.median())
print('Mann-Whitney U statistic:', u_statistic)
print('P-value:', p_value)

if p_value < 0.05:
    print('Result: Reject the null hypothesis.')
    print('There is evidence of a difference in turnover distributions.')
else:
    print('Result: Fail to reject the null hypothesis.')
    print('There is insufficient evidence of a difference in turnover distributions.')
""")

markdown("""## 9. Regression Analysis

### Objective

Examine whether daily market trading volume can explain variation in daily market turnover.

The model uses a chronological training and testing split to avoid randomly mixing dates.
This is an exploratory relationship model, not a guaranteed market forecasting system.
""")

code("""regression_data = daily_market[
    ['total_volume', 'total_turnover']
].dropna().sort_index()

X = regression_data[['total_volume']]
y = regression_data['total_turnover']

split_index = int(len(regression_data) * 0.8)

X_train, X_test = X.iloc[:split_index], X.iloc[split_index:]
y_train, y_test = y.iloc[:split_index], y.iloc[split_index:]

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print('Regression intercept:', model.intercept_)
print('Regression coefficient:', model.coef_[0])
print('MAE:', mae)
print('RMSE:', rmse)
print('R-squared:', r2)

plt.figure(figsize=(10, 6))
plt.scatter(y_test, predictions, alpha=0.7)
plt.xlabel('Actual Daily Turnover')
plt.ylabel('Predicted Daily Turnover')
plt.title('Actual vs Predicted Daily Market Turnover')
plt.tight_layout()
plt.show()
""")

markdown("""## 10. Key Business Findings

Generate findings directly from the dataset.
""")

code("""print('CAPSTONE BUSINESS FINDINGS')
print('=' * 55)

print('Total records:', len(data))
print('Companies analysed:', data['symbol'].nunique())
print('Trading days:', data['date'].nunique())

print('\\nTop 5 companies by turnover:')
display(top_turnover.head(5).to_frame('Total Turnover'))

print('\\nTop 5 companies by volume:')
display(top_volume.head(5).to_frame('Total Volume'))

highest_month = monthly_records.idxmax()
print('\\nMonth with the highest company-day records:', highest_month)
print('Number of records:', monthly_records.max())

print('\\nAverage daily market turnover:', daily_market['total_turnover'].mean())
print('Average daily market volume:', daily_market['total_volume'].mean())
print('Average daily trades:', daily_market['total_trades'].mean())
""")

markdown("""## 11. Business Recommendations

Based on the analysis, the following recommendations can guide market monitoring and further business research.

1. **Monitor high-turnover companies:** Regularly examine companies with the highest cumulative turnover to understand where substantial trading value is concentrated.

2. **Track trading volume separately:** Analyse high-volume companies independently from high-turnover companies. Volume and turnover measure different aspects of market activity.

3. **Build monthly monitoring reports:** Compare monthly trading activity, turnover and volume to identify unusual changes and support timely investigation.

### Important limitation

Trading activity alone does not establish investment quality or predict future stock performance. These findings describe historical market activity in the 2024 dataset and should not be treated as investment recommendations.
""")

markdown("""## 12. Conclusion

This project analysed NSE stock market data for 2024 using Python.

The analysis covered data quality, exploratory data analysis, monthly activity, company-level turnover and volume, return distributions, correlation analysis, hypothesis testing and regression.

The findings demonstrate how structured data analysis can help stakeholders understand market activity and identify areas for further investigation.

**Project outcome:** An end-to-end data analysis workflow from raw data to business findings and actionable recommendations.
""")

notebook['cells'] = cells
notebook['metadata'] = {
    'kernelspec': {
        'display_name': 'Python 3',
        'language': 'python',
        'name': 'python3'
    },
    'language_info': {
        'name': 'python'
    }
}

output_path = Path('notebooks/indian_business_capstone.ipynb')
nbf.write(notebook, output_path)

print('SUCCESS: Capstone notebook created!')
print('Location:', output_path.resolve())
print('Total cells:', len(cells))
