# Virtual Columns in Pandas 

A small project to add computed columns to a DataFrame using simple arithmetic expressions (`+`, `-`, `*`).  

## Function

```python
def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame
```
df – a pandas DataFrame         
role – expression using existing columns  
new_column – name of the new column

If any column or expression is invalid → returns an empty DataFrame.

## Example Usage
```python
import pandas as pd
from solution import add_virtual_column

df = pd.DataFrame([[10, 5], [3, 2]], columns=["quantity", "price"])
df_new = add_virtual_column(df, "quantity * price", "total")
print(df_new)
```

## Output:

```python
   quantity  price  total
0        10      5     50
1         3      2      6
```

## Running Tests
```python
python test_virtual_column1.py
```

## Expected output:
```python
All tests passed ✅
```
<img width="533" height="326" alt="Screenshot 2026-03-04 at 13 31 04" src="https://github.com/user-attachments/assets/6d5c7783-d736-4368-8adc-f846a46120f7" />

## Project Files

solution.py - function implementation          
test_virtual_column1.py - unit tests             
task1.pdf - assignment description


