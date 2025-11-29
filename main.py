import zipfile
import os

# Step 1: Unzip the file
with zipfile.ZipFile('archive (1).zip', 'r') as zip_ref:
    zip_ref.extractall('data')  # it will unzip into a folder named "data"

# Step 2: Show what files were extracted
print("✅ Files extracted to 'data' folder:")
print(os.listdir('data'))
import pandas as pd

# Corrected path (lowercase 'data' folder)
medal_count = pd.read_excel('data/Medals.xlsx')

# Display the first few rows
print(medal_count.head())
# Calculate the mean of the 'Total' column
mean_total = medal_count['Total'].mean()

# Print the result
print("Average total medals:", mean_total)
import numpy as np
np.average(medal_count["Gold"],weights=medal_count["Total"])
weighted_gold = np.average(medal_count["Gold"], weights=medal_count["Total"])
print(weighted_gold)
#Trimmed_mean
from scipy.stats import trim_mean

# Remove 10% of lowest and highest Gold values before averaging
trimmed_mean = trim_mean(medal_count["Gold"], proportiontocut=0.1)

print("Trimmed mean of Gold medals:", trimmed_mean)
#Median
median_total = medal_count["Total"].median()
print("Median of total medals:", median_total)
#weighted median
import numpy as np

def weighted_median(values, weights):
    """Compute the weighted median of a dataset."""
    values, weights = np.array(values), np.array(weights)
    
    # Sort values and weights together by the values
    sorted_indices = np.argsort(values)
    values, weights = values[sorted_indices], weights[sorted_indices]
    
    # Compute the cumulative sum of weights
    cumulative_weight = np.cumsum(weights)
    total_weight = np.sum(weights)
    
    # Find where cumulative weight passes half of total weight
    median_idx = np.searchsorted(cumulative_weight, total_weight / 2)
    
    return values[median_idx]

# Calculate weighted median for 'Gold' medals, weighted by 'Total'
w_median_gold = weighted_median(medal_count["Gold"], medal_count["Total"])
print("Weighted median of Gold medals:", w_median_gold)
#Variance
from statistics import variance

var_gold = variance(medal_count["Gold"].tolist())
print("Variance of Gold medals:", var_gold)
#Standard deviation
from statistics import stdev

std_gold = stdev(medal_count["Gold"].tolist())
print("Standard deviation of Gold medals:", std_gold)
from statistics import mean

# Convert Gold medals to a list
gold_list = medal_count["Gold"].tolist()

# Calculate the mean
mean_gold = mean(gold_list)

# Calculate Mean Absolute Deviation
mad_gold = mean([abs(x - mean_gold) for x in gold_list])

print("Mean Absolute Deviation of Gold medals:", mad_gold)
from statistics import median

# Convert Gold medals to a list
gold_list = medal_count["Gold"].tolist()

# Calculate the median
median_gold = median(gold_list)

# Calculate Median Absolute Deviation
mad_median_gold = median([abs(x - median_gold) for x in gold_list])

print("Median Absolute Deviation of Gold medals:", mad_median_gold)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.boxplot([
    medal_count["Gold"].tolist(),
    medal_count["Silver"].tolist(),
    medal_count["Bronze"].tolist()
], labels=["Gold", "Silver", "Bronze"])

plt.title("Box Plot of Medal Counts")
plt.ylabel("Medal Count")

plt.show()
import matplotlib.pyplot as plt

# Extract values as lists
gold = medal_count["Gold"].tolist()
silver = medal_count["Silver"].tolist()

# Scatter plot
plt.figure(figsize=(6, 4))
plt.scatter(gold, silver)

plt.title("Scatter Plot: Gold vs Silver Medals")
plt.xlabel("Gold Medals")
plt.ylabel("Silver Medals")

plt.show()
import matplotlib.pyplot as plt

# Extract values as lists
gold = medal_count["Gold"].tolist()
silver = medal_count["Silver"].tolist()

plt.figure(figsize=(6, 4))

# Hexagonal binning plot
plt.hexbin(gold, silver, gridsize=15, cmap='viridis')  # you can change gridsize/cmap

plt.title("Hexbin Plot: Gold vs Silver Medals")
plt.xlabel("Gold Medals")
plt.ylabel("Silver Medals")

# Add a color bar to show counts
cb = plt.colorbar()
cb.set_label('Count in bin')

plt.show()
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

# Extract values
gold = np.array(medal_count["Gold"].tolist())
silver = np.array(medal_count["Silver"].tolist())

# Create a grid for contouring
x = gold
y = silver

# Perform kernel density estimation (KDE)
kde = gaussian_kde([x, y])

# Grid settings
xmin, xmax = x.min(), x.max()
ymin, ymax = y.min(), y.max()

xx, yy = np.mgrid[xmin:xmax:100j, ymin:ymax:100j]
positions = np.vstack([xx.ravel(), yy.ravel()])
density = np.reshape(kde(positions), xx.shape)

# Plot
plt.figure(figsize=(6, 5))
plt.contourf(xx, yy, density, cmap="viridis")
plt.colorbar(label="Density")
plt.scatter(x, y, s=10, color="white", alpha=0.6)  # overlay raw data

plt.title("Contour Plot: Gold vs Silver Medal Density")
plt.xlabel("Gold Medals")
plt.ylabel("Silver Medals")

plt.show()
import matplotlib.pyplot as plt

# Extract data
gold = medal_count["Gold"].tolist()
silver = medal_count["Silver"].tolist()
bronze = medal_count["Bronze"].tolist()

plt.figure(figsize=(8, 5))

# Create the violin plot
plt.violinplot([gold, silver, bronze], showmeans=True, showmedians=True)

# Label the groups
plt.xticks([1, 2, 3], ["Gold", "Silver", "Bronze"])

plt.title("Violin Plot of Medal Counts")
plt.ylabel("Medal Count")

plt.show()




