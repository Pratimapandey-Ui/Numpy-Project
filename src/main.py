import numpy as np

# ===================== LOAD DATA =====================

data = np.genfromtxt(
     "../data/stock_data.csv",
    delimiter=",",
    dtype=None,
    names=True,
    encoding="utf-8"
)

print(data)
print(data.shape)
print(data.dtype)
print(data[0])
print(data.dtype.names)


# ===================== GET COLUMNS =====================

dates = data["Date"]
open_price = data["Open"]
high = data["High"]
low = data["Low"]
close = data["Close"]
volume = data["Volume"]

print(close[:10])


# ===================== BASIC STATISTICS =====================

average_closing_price = np.mean(close)
median_closing_price = np.median(close)
min_closing_price = np.min(close)
max_closing_price = np.max(close)
std_closing_price = np.std(close)

print("\nPRICE STATISTICS")

print("Average:", average_closing_price)
print("Median:", median_closing_price)
print("minimum:", min_closing_price)
print("maximum:", max_closing_price)
print("Standard Deviation:", std_closing_price)

price_range = np.max(close) - np.min(close)

print("Price range:", price_range)


# ===================== HIGHEST CLOSING PRICE =====================

max_index = np.argmax(close)

print("\nHIGHEST CLOSING PRICE")

print("Index:", max_index)
print("Date:", dates[max_index])
print("Close:", close[max_index])


# ===================== LOWEST CLOSING PRICE =====================

min_index = np.argmin(close)

print("\nLOWEST CLOSING PRICE")

print("Index:", min_index)
print("Date:", dates[min_index])
print("Close:", close[min_index])


# ===================== DAILY RETURNS =====================

daily_returns = ((close[1:] - close[:-1]) / close[:-1]) * 100

print("\nDAILY RETURNS")

print("Average daily returns:", np.mean(daily_returns))


# ===================== BEST DAY =====================

best_day = np.argmax(daily_returns)

print("\nBEST DAY")

print("Best return:", daily_returns[best_day])
print("Date:", dates[best_day + 1])


# ===================== WORST DAY =====================

worst_day = np.argmin(daily_returns)

print("\nWORST DAY")

print("Worst return:", daily_returns[worst_day])
print("Date:", dates[worst_day + 1])


# ===================== VOLATILITY =====================

movement = np.abs(daily_returns)

most_volatile = np.argmax(movement)

print("\nVOLATILITY")

print("Most Volatile Return:", daily_returns[most_volatile])
print("Date:", dates[most_volatile + 1])

print("Daily Return Standard Deviation:", np.std(daily_returns))


# ===================== MOST VOLATILE DAY DETAILS =====================

idx = most_volatile + 1

print("\nTHE DAY THAT EXPERIENCED THE LARGEST DAILY MOVEMENT")

print("Date:", dates[idx])
print("Open:", open_price[idx])
print("High:", high[idx])
print("Low:", low[idx])
print("Close:", close[idx])
print("Volume:", volume[idx])


# ===================== VOLUME RELATION WITH VOLATILITY =====================

average_volume = np.mean(volume)

volatile_day_volume = volume[idx]

volume_ratio = volatile_day_volume / average_volume

print("\nVOLUME ANALYSIS")

print("Average Volume:", average_volume)
print("Volume on most volatile day:", volatile_day_volume)
print("Volume ratio:", volume_ratio)


# ===================== RETURN VS VOLUME =====================

volume_for_returns = volume[1:]

correlation = np.corrcoef(
    daily_returns,
    volume_for_returns
)[0, 1]

print("\nRETURN VS VOLUME")

print("Correlation:", correlation)


# ===================== MOVEMENT VS VOLUME =====================

correlation_movement_volume = np.corrcoef(
    movement,
    volume_for_returns
)[0, 1]

print("Movement-Volume Correlation:", correlation_movement_volume)


# ===================== TOP 10 MOST VOLATILE DAYS =====================

print("\nTOP 10 MOST VOLATILE DAYS")

top_10_indices = np.argsort(movement)[-10:]

top_10_indices = top_10_indices[::-1]

for i in top_10_indices:
    print(
        "Date:", dates[i + 1],
        "| Return:", daily_returns[i],
        "| Volume:", volume[i + 1]
    )


# ===================== HIGH VOLATILITY DAYS =====================

high_volatility = movement > 2

print("\nHIGH VOLATILITY DAYS")

print(
    "No of high volatility days:",
    np.sum(high_volatility)
)


# ===================== HIGH VOLATILITY RETURNS =====================

high_volatility_returns = daily_returns[high_volatility]

print("High volatility returns:")
print(high_volatility_returns)


# ===================== PERCENTAGE OF HIGH VOLATILITY DAYS =====================

percentage_high_volatility = (
    np.sum(high_volatility) / len(daily_returns)
) * 100

print(
    "Percentage of high-volatility days:",
    percentage_high_volatility
)


# ===================== HIGH VOLATILITY VS NORMAL DAYS =====================

normal_days = movement <= 2

high_vol_volume = np.mean(
    volume[1:][high_volatility]
)

normal_volume = np.mean(
    volume[1:][normal_days]
)

print("\nVOLUME COMPARISON")

print(
    "Average volume on high-volatility days:",
    high_vol_volume
)

print(
    "Average volume on normal days:",
    normal_volume
)


# ===================== CONCLUSION =====================

print("\nCONCLUSION")

print(
    "Movement-Volume Correlation:",
    correlation_movement_volume
)

print(
    "High-volatility days had",
    ((high_vol_volume - normal_volume) / normal_volume) * 100,
    "% higher average volume"
)


