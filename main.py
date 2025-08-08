from etl.extract import extract_from_csv
from etl.transform import transform
from etl.load import load_to_postgres
def run_etl():
    #Step 1:Extract
    df_raw = extract_from_csv('Data/orders.csv')
    print("Data extracted")
    print(df_raw)

    #Step 2: 
    df_clean = transform(df_raw)
    print("Data Transformed")
    print(df_clean)

    #Step 3:
    load_to_postgres(df_clean)
    print("Data Loaded")

if __name__=="__main__":
    run_etl()