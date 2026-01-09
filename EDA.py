import matplotlib.pyplot as plt
import seaborn as sns  
import pandas as pd


df = pd.read_csv("labeled_data.csv")

def plot_fraud_distribution(df):
    fraud_counts = df['is_fraud'].value_counts()
    plt.figure(figsize=(6, 4))
    sns.barplot(x=fraud_counts.index, y=fraud_counts.values, palette='viridis')
    plt.xticks([0, 1], ['Non-Fraud', 'Fraud'])
    plt.ylabel('Number of Transactions')
    plt.title('Distribution of Fraudulent vs Non-Fraudulent Transactions')
    plt.show()

plot_fraud_distribution(df)
def plot_transactions_over_time(df):
    df['date'] = pd.to_datetime(df['date'])
    daily_transactions = df.groupby(df['date'].dt.date).size()
    plt.figure(figsize=(12, 6))
    daily_transactions.plot()
    plt.xlabel('Date')
    plt.ylabel('Number of Transactions')
    plt.title('Daily Transactions Over Time')
    plt.show()

plot_transactions_over_time(df)

def plot_mcc_distribution(df):
    top_mcc = df['merchant_category'].value_counts().head(10)
    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_mcc.index.astype(str), y=top_mcc.values, palette='magma')
    plt.xlabel('MCC Code')
    plt.ylabel('Number of Transactions')
    plt.title('Top 10 Merchant Category Codes (MCC)')
    plt.show()
plot_mcc_distribution(df)

def plot_amount_distribution(df):
    plt.figure(figsize=(10, 6))
    sns.histplot(df['amount'], bins=50, kde=True, color='blue')
    plt.xlabel('Transaction Amount')
    plt.ylabel('Frequency')
    plt.title('Distribution of Transaction Amounts')
    plt.xlim(0, df['amount'].quantile(0.99))  
    plt.show()
plot_amount_distribution(df)