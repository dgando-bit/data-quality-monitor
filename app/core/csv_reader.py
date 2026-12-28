import pandas as pd


def read_csv(source) -> pd.DataFrame:
    return pd.read_csv(
        source,
        sep=None,
        engine="python",
    )