import pandas as pd

def extract_data():

    features_df = pd.read_csv(r"F:\Rehab work\Data Engineering Projects\Retail_project\Data\Features_dataset.csv")
    sales_df = pd.read_csv(r"F:\Rehab work\Data Engineering Projects\Retail_project\Data\sales_dataset.csv")
    stores_df = pd.read_csv(r"F:\Rehab work\Data Engineering Projects\Retail_project\Data\stores_dataset.csv")

    print('Featurs Dataset')
    print(features_df.head())
    print(features_df.dtypes)


    print('Sales Dataset')
    print(sales_df.head())
    print(sales_df.dtypes)

    print('Stores Dataset')
    print(sales_df.head())
    print(sales_df.dtypes)

    return features_df, sales_df, stores_df


