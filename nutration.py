import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("menu.csv")

calories = df['Calories']

mean_cal = calories.mean()
df['Calories'].fillna(mean_cal, inplace=True)

print(f"Missing values after filling: {df['Calories'].isnull().sum()}")
print("All missing values have been replaced with the mean value.")

calories = df['Calories']

movies = df[df['Category'] == 'Beverages'].copy()

bins = range(0, int(calories.max()) + 100, 100)
freq_table = pd.cut(calories, bins=bins).value_counts().sort_index()

print("Frequency Table:\n", freq_table)

mean_val = calories.mean()
median_val = calories.median()
mode_val = calories.mode()[0]
std_val = calories.std()

print(f"Mean: {mean_val}")
print(f"Median: {median_val}")
print(f"Mode: {mode_val}")
print(f"Standard Deviation: {std_val}")

plt.hist(calories, bins=bins)
plt.xlabel("Calories")
plt.ylabel("Frequency")
plt.title("Histogram of Calories")
plt.show()

min_val = calories.min()
max_val = calories.max()

print(f"Minimum: {min_val}")
print(f"Maximum: {max_val}")
print(f"Range: {max_val - min_val}")

lower = mean_val - std_val
upper = mean_val + std_val

within_std = calories[(calories >= lower) & (calories <= upper)]

print(f"Items within 1 Std Dev: {len(within_std)}")
print(f"Total Items: {len(calories)}")