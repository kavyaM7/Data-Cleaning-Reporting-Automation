import pandas as pd
import matplotlib.pyplot as plt

# Load raw data
df = pd.read_csv('raw_data.csv')

# Clean data
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].median(), inplace=True)
df['Department'] = df['Department'].str.upper()
df.drop_duplicates(inplace=True)

# Export cleaned data
df.to_excel('cleaned_data.xlsx', index=False)

# Summary report
summary = df.describe()
summary.to_excel('summary_report.xlsx')

# Visualization
df['Department'].value_counts().plot(kind='bar')
plt.title('Employees per Department')
plt.tight_layout()
plt.show()

print('Automation completed successfully')
