import pandas as pd

min_low_fat = 'Y'
min_recyclable = 'Y'

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    is_both = (products["low_fats"] == 'Y') & (products["recyclable"] == 'Y')
    return products.loc[is_both, ["product_id"]]