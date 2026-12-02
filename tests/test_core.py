import pandas as pd
from app.core.profiler import profile_dataset

def test_profile():
    df = pd.DataFrame({"value": range(10)})
    assert profile_dataset(df)["rows"] == 10
