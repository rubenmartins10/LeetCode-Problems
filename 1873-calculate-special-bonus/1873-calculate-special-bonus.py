import pandas as pd
import numpy as np

def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    condition = (~employees["name"].str.startswith("M")) & (employees["employee_id"] % 2 != 0)
    employees["bonus"] = np.where(condition, employees["salary"], 0)
    result = employees[["employee_id", "bonus"]]
    result = result.sort_values("employee_id")
    return result