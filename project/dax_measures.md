# DAX Basics — Week 3 Day 2

## Dataset
Table: `retail_sales_dataset`

## 1. Total Sales
```dax
Total Sales = SUM('retail_sales_dataset'[Total Amount])
```
Calculates the total sales amount across all transactions.

## 2. Clothing Sales
```dax
Clothing Sales =
CALCULATE(
    [Total Sales],
    'retail_sales_dataset'[Product Category] = "Clothing"
)
```
Uses CALCULATE() to filter sales and calculate only Clothing category sales.

## 3. Year-to-Date Sales
```dax
YTD Sales =
CALCULATE(
    [Total Sales],
    DATESYTD('retail_sales_dataset'[Date])
)
```
Calculates cumulative sales from the beginning of the year to the selected date. A proper date table is recommended for reliable time intelligence.

## 4. Running Total Sales
```dax
Running Total Sales =
CALCULATE(
    SUM('retail_sales_dataset'[Total Amount]),
    FILTER(
        ALL('retail_sales_dataset'),
        'retail_sales_dataset'[Date]
            <= EARLIER('retail_sales_dataset'[Date])
    )
)
```
Calculates cumulative sales up to each transaction date. EARLIER() accesses the outer row context in the calculated column.

## 5. Profit Margin %
```dax
Profit Margin % =
DIVIDE(
    'retail_sales_dataset'[Total Amount] -
    ('retail_sales_dataset'[Total Amount] * 0.70),
    'retail_sales_dataset'[Total Amount],
    0
) * 100
```
Demonstrates profit margin calculation using an assumed cost of 70% of sales. This is an educational assumption, not actual profit data.

## DAX Concepts

### Measure vs Calculated Column
- Measure: Calculated dynamically based on filter context.
- Calculated Column: Calculated for each row and stored in the data model.

### Row Context
Evaluates an expression for the current row.

### Filter Context
Determines which rows are included in a calculation based on filters, slicers, and report selections.

### Context Transition
CALCULATE() converts an existing row context into filter context, allowing calculations to respond to the current row's values.

## Tools Used
- Microsoft Power BI Desktop
- Data Analysis Expressions (DAX)
- Git and GitHub