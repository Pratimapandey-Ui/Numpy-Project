# Stock Data Analysis using NumPy

A beginner-to-intermediate data analysis project built using **Python and NumPy**.

The project analyzes historical stock market data from a CSV file and uses NumPy to calculate price statistics, daily returns, volatility, and the relationship between trading volume and price movements.

## Project Overview

The main goal of this project was to practice NumPy on a real-world style dataset instead of only working with small example arrays.

The analysis includes:

- Basic stock price statistics
- Highest and lowest closing prices
- Daily percentage returns
- Best and worst trading days
- Daily volatility
- Most volatile trading day
- Top 10 most volatile days
- Trading volume analysis
- Correlation between volume and returns
- Correlation between volume and price movement
- High-volatility vs normal days

## Technologies Used

- Python
- NumPy
- CSV data

## Dataset

The dataset contains historical stock data with the following fields:

- `Date` - Trading date
- `Open` - Opening price
- `High` - Highest price during the day
- `Low` - Lowest price during the day
- `Close` - Closing price
- `Volume` - Trading volume

## NumPy Concepts Used

This project helped me practice:

- NumPy arrays
- Structured arrays
- Array indexing
- Array slicing
- Boolean indexing
- `np.mean()`
- `np.median()`
- `np.min()`
- `np.max()`
- `np.std()`
- `np.argmax()`
- `np.argmin()`
- `np.abs()`
- `np.argsort()`
- `np.corrcoef()`
- Array arithmetic
- Array alignment using slicing

## Analysis Performed

### 1. Basic Price Statistics

Calculated:

- Average closing price
- Median closing price
- Minimum closing price
- Maximum closing price
- Standard deviation
- Price range

### 2. Daily Returns

Daily percentage return is calculated using:

Daily Return = ((Today's Close - Yesterday's Close) / Yesterday's Close) × 100

This helps measure how much the stock price changed from one trading day to the next.

### 3. Volatility

Absolute daily returns were used to measure the size of daily price movements regardless of direction.

For example:

- `+5%` movement → `5%`
- `-5%` movement → `5%`

This allows positive and negative large movements to both be treated as high volatility.

### 4. Most Volatile Days

`np.argmax()` and `np.argsort()` were used to identify:

- The single most volatile day
- The top 10 most volatile days

### 5. Volume Analysis

The project compares trading volume on high-volatility days with volume on normal days.

A day was classified as high-volatility when:

`Absolute Daily Return > 2%`

### 6. Correlation Analysis

Two correlations were calculated:

#### Return vs Volume

This checks whether the direction of daily returns is related to trading volume.

#### Movement vs Volume

This uses the absolute daily return and checks whether larger price movements tend to occur with higher trading volume.

The second measure is more useful for studying the relationship between **volatility and volume**.

## Key Findings

From the dataset:

- The largest daily movement was approximately **6.98%**
- Daily return standard deviation was approximately **1.77%**
- The correlation between movement and volume was approximately **0.49**
- High-volatility days had higher average trading volume than normal days

The results suggest a **moderate positive relationship** between large price movements and trading volume in this dataset.

However, correlation does not mean causation. The analysis does not prove that higher volume causes larger price movements.

## Project Structure

```text
Numpy-Project/
│
├── data/
│   └── stock_data.csv
│
├── src/
│   └── main.py
│
└── README.md