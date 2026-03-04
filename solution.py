import pandas as pd
 
def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame: 
    role = role.strip() 

    tmp = role
    for op in "+-*":
        tmp = tmp.replace(op, " ")
    column_names = tmp.split()

    for name in column_names:
        if not all(c.isalpha() or c == '_' for c in name):
            return pd.DataFrame()
        if name not in df.columns:
            return pd.DataFrame()
    
    if not new_column or not all(c.isalpha() or c == '_' for c in new_column):
        return pd.DataFrame()
    
    expr = role 
    for name in column_names:
        expr = expr.replace(name, f"df['{name}']")

    try:
        df2 = df.copy()
        df2[new_column] = eval(expr)
        return df2
    except Exception:
        return pd.DataFrame([])
    
