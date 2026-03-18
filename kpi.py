import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 📥 LOAD DATA
# =========================
df = pd.read_excel("data.xlsx")

# Convert date
df["Created At"] = pd.to_datetime(df["Created At"])

# =========================
# 🧹 CLEAN DATA
# =========================
df = df.dropna()  # remove empty rows

# Keep only valid devices (example filter)
df = df[df["Name"].str.contains("Modem", na=False)]

# =========================
# 📊 FEATURE ENGINEERING
# =========================
df["Day"] = df["Created At"].dt.date
df["Hour"] = df["Created At"].dt.hour

# =========================
# 📈 ANALYSIS
# =========================

# Count per Name
count_by_name = df["Name"].value_counts()

# Count per day
count_by_day = df.groupby("Day").size()

# =========================
# 📊 CHARTS
# =========================

# 1️⃣ BAR CHART
plt.figure()
count_by_name.plot(kind="bar", color="skyblue")
plt.title("Devices Count by Name")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# 2️⃣ LINE CHART (trend over time)
plt.figure()
count_by_day.plot(kind="line", marker="o")
plt.title("Devices Created Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

# 3️⃣ PIE CHART
plt.figure()
count_by_name.plot(kind="pie", autopct="%1.1f%%")
plt.title("Distribution by Device Name")
plt.ylabel("")
plt.savefig("pie_chart.png")
plt.close()

# =========================
# 📁 EXPORT TO EXCEL DASHBOARD
# =========================
with pd.ExcelWriter("dashboard.xlsx", engine="xlsxwriter") as writer:
    df.to_excel(writer, sheet_name="Clean Data", index=False)
    count_by_name.to_excel(writer, sheet_name="Stats")
    count_by_day.to_excel(writer, sheet_name="Trends")

    workbook = writer.book
    sheet = writer.sheets["Clean Data"]

    # Insert charts
    sheet.insert_image("H2", "bar_chart.png")
    sheet.insert_image("H20", "line_chart.png")
    sheet.insert_image("H38", "pie_chart.png")

print("✅ Dashboard created: dashboard.xlsx")