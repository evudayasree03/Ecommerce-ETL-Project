import sqlalchemy

def load_to_postgres(df):
    # Use %40 instead of @ in the password
    engine = sqlalchemy.create_engine('postgresql://postgres:password@localhost:5432/ecommerce')

    df.to_sql('orders', engine, if_exists='replace', index=False)
    print("Data loaded to PostgreSQL.")
