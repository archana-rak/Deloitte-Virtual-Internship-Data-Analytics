import pandas as pd

# Load the Excel file
df = pd.read_excel("data/Task_5_Equality_Table.xlsx")

# Define classification rules
def classify(score):
    if -10 <= score <= 10:
        return "Fair"
    elif (-20 <= score < -10) or (10 < score <= 20):
        return "Unfair"
    else:
        return "Highly Discriminative"

# Apply classification
df["Equality class"] = df["Equality Score"].apply(classify)

# Save updated Excel
df.to_excel("deliverables/Task_5_Equality_Table_Updated.xlsx", index=False)
