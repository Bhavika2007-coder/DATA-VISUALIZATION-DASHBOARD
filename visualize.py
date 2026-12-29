from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

folder = Path(__file__).parent
df = pd.read_csv(folder / "tips.csv")
days = ["Thur", "Fri", "Sat", "Sun"]
sales = df.groupby("day")["total_bill"].sum().reindex(days)

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(2, 3, figsize=(16, 9))

# Bar chart
ax[0, 0].bar(days, sales, color=sns.color_palette("Blues", 4))
ax[0, 0].set(title="Total sales by day", xlabel="Day", ylabel="Sales")

# Line chart
sns.lineplot(data=df, x="size", y="total_bill", hue="time", marker="o",
             errorbar=None, ax=ax[0, 1])
ax[0, 1].set(title="Average bill by group size", xlabel="People", ylabel="Average bill")
ax[0, 1].legend(title="Meal")

# Pie chart
ax[0, 2].pie(sales, labels=days, autopct="%1.1f%%", colors=sns.color_palette("pastel"))
ax[0, 2].set_title("Share of sales by day")

# Histogram
ax[1, 0].hist(df["total_bill"], bins=20, color="teal", edgecolor="white")
ax[1, 0].set(title="Bill amount distribution", xlabel="Total bill", ylabel="Number of bills")

# Scatter plot
sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", ax=ax[1, 1])
ax[1, 1].set(title="Bill vs tip", xlabel="Total bill", ylabel="Tip")
ax[1, 1].legend(title="Meal")

# Key insights panel
ax[1, 2].axis("off")
ax[1, 2].text(0, 0.9, "Key insights\n\n"
    "• Saturday has the highest sales\n"
    "• Weekends bring most of the revenue\n"
    "• Most bills are small to medium\n"
    "• Bigger groups generally spend more\n"
    "• Bigger bills tend to get bigger tips",
    va="top", fontsize=13)

fig.suptitle("Restaurant Sales Dashboard", fontsize=18, fontweight="bold")
plt.tight_layout()
plt.savefig(folder / "dashboard.png", dpi=150)
print("Saved dashboard.png")
plt.show()