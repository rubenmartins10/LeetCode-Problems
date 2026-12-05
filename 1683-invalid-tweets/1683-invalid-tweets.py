import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    invalid = tweets["content"].str.len() > 15
    result = tweets.loc[invalid, ["tweet_id"]]
    return result