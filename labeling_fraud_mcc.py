import json
import pandas as pd
with open('raw/mcc_codes.json', 'r') as f:
    mcc_codes = json.load(f)
with open('raw/train_fraud_labels.json', 'r') as f:
         fraud_labels=json.load(f) 
df = pd.read_csv("merged_trimmed_data.csv")
if 'target' in fraud_labels:
       fraud_labels=fraud_labels['target']
def label_fraud_transactions(df, fraud_labels):
       df['mcc']=df['mcc'].astype(str)
       df['merchant_category'] = df['mcc'].map(mcc_codes).fillna('Unknown')

       labels_df = (pd.DataFrame.from_dict(fraud_labels, orient='index').reset_index().rename(columns={'index': 'transaction_id', 0: 'is_fraud'}))
       labels_df['transaction_id'] = labels_df['transaction_id'].astype(str)
       df['id_tx'] = df['id_tx'].astype(str)


       df = df.merge(labels_df, left_on='id_tx', right_on='transaction_id', how='left')
       df['is_fraud'] = df['is_fraud'].str.lower().map({'true': 1, 'false': 0}).fillna(0)
       df.drop(columns=['transaction_id'], inplace=True)
       return df


labeled_df = label_fraud_transactions(df, fraud_labels)
labeled_df.to_csv("labeled_data.csv", index=False)