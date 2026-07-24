from sqlalchemy import create_engine
import pandas as pd

from config import DATABASE_URL

engine = create_engine(DATABASE_URL)


def get_dataframe(query):

    return pd.read_sql(
        query,
        engine
    )


if __name__ == "__main__":

    query = """
    SELECT *
    FROM forecasting_dataset_final
    LIMIT 5;
    """

    df = get_dataframe(query)

    print(df)