from ETL.extract import extract_data
from ETL.transform import transform_data
from ETL.load import load_data

def run_pipeline():
    print('Pipeline started')

    features_df, sales_df, stores_df = extract_data()
    fact_sales, dim_store, dim_date, dim_feature = transform_data(features_df, sales_df, stores_df)
    load_data(fact_sales, dim_store, dim_date, dim_feature)

    print('Pipeline completed, Data loaded to postgres successfully')

if __name__ == '__main__':
    run_pipeline()

