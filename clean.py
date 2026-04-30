import pandas as pd
from ucimlrepo import fetch_ucirepo

print("Fetching Bank Marketing dataset from UCI...")
bank_marketing = fetch_ucirepo(id=222)

X = bank_marketing.data.features
y = bank_marketing.data.targets

df = pd.concat([X, y], axis=1)

print("Engineering Funnel Stages...")

df['Stage_1_Contacted'] = 1


df['Stage_2_Engaged'] = df['duration'].apply(lambda x: 1 if x > 60 else 0)

df['Stage_3_Converted'] = df['y'].apply(lambda val: 1 if val == 'yes' else 0)

output_file = 'cleaned_bank_funnel.csv'
df.to_csv(output_file, index=False)

print(f"Success! Your data is saved as '{output_file}' and ready for Power BI.")