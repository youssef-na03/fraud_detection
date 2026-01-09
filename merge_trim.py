import pandas as pd

CARDS_PATH = "cards_data.csv"
TRANSACTIONS_PATH = "transactions_data.csv"
USERS_PATH = "users_data.csv"

def load_merge_and_trim_data():

    cards_df = pd.read_csv(CARDS_PATH)
    transactions_df = pd.read_csv(TRANSACTIONS_PATH)
    users_df = pd.read_csv(USERS_PATH)

    merged_df = pd.merge(
        transactions_df,
        cards_df,
        left_on="card_id",
        right_on="id",
        how="left",
        suffixes=("_tx", "_cards")
    )

    merged_df = pd.merge(
        merged_df,
        users_df,
        left_on="client_id_tx",
        right_on="id",
        how="left",
        suffixes=("_tx", "_users")
    )
    merged_df['date'] = pd.to_datetime(merged_df['date'])
    merged_df = merged_df[merged_df['date'] >= '2019-10-01']

    
    return merged_df.to_csv("lab.csv", index=False)


df = load_merge_and_trim_data()
