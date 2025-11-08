# data_analysis.py

import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    # اگر فایل واقعی نداری، از داده‌ی نمونه استفاده می‌کنیم
    data = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Sales": [1200, 1500, 1700, 1600, 2100, 2500],
        "Profit": [300, 420, 460, 390, 580, 700]
    }
    df = pd.DataFrame(data)
    df.to_csv("sales.csv", index=False)
    return df

def analyze_data(df):
    print("📊 آمار کلی فروش:\n")
    print(df.describe())

    print("\n📈 بیشترین فروش:")
    print(df[df["Sales"] == df["Sales"].max()])

    print("\n📉 کمترین فروش:")
    print(df[df["Sales"] == df["Sales"].min()])

def plot_data(df):
    plt.figure(figsize=(8, 5))
    plt.plot(df["Month"], df["Sales"], marker="o", label="Sales")
    plt.plot(df["Month"], df["Profit"], marker="s", label="Profit")
    plt.title("Monthly Sales and Profit")
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def main():
    print("📈 تحلیل داده فروش با Pandas")
    df = load_data()
    analyze_data(df)
    plot_data(df)

if __name__ == "__main__":
    main()
