import pandas as pd
from datetime import datetime

def preprocess():
    df = pd.read_csv("sample.csv")
    print("Data loading succeed!")

    df['total_purchase'] = df['quantity'] * df['price']
    df = df.groupby(['customer_id'], as_index=False).agg(
        sum_total_purchase=('sum', 'total_purchase'),
        count_purchase=('count', 'purchasing_date')
    )
    print("Data aggregation succeed!")

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    # output_filename = f"sample_output_{timestamp}.csv"
    output_filename = f"sample_output.csv"
    df.to_csv(output_filename, index=False)
    print("Output saved!")

if __name__ == "__main__":
    preprocess()