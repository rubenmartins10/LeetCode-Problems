import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    without_read = views["author_id"] == views["viewer_id"]
    result = views.loc[without_read, ["author_id"]].rename(columns={"author_id": "id"})
    result = result.drop_duplicates()
    result = result.sort_values("id")
    return result