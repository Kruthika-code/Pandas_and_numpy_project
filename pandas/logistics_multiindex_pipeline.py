Project Scenario:
You are building a modular inventory audit pipeline for a national logistics network operating across multiple warehouses and product categories.
Operations wants a clean, chainable .pipe() workflow that flags low-stock SKUs,
sets a hierarchical (Warehouse, Category) MultiIndex for fast cross-sectional lookups using .xs(), and summarizes stock health by warehouse.
import pandas as pd

# Project Scenario:
# Build a modular .pipe() inventory pipeline with a (Warehouse, Category) MultiIndex
# and cross-sectional slicing (.xs) to audit stock health across hubs.

inventory_data = {
    'Warehouse': ['BLR_Hub', 'BLR_Hub', 'BLR_Hub', 'MUM_Hub', 'MUM_Hub', 'DEL_Hub', 'DEL_Hub'],
    'Category': ['Electronics', 'Apparel', 'Home', 'Electronics', 'Apparel', 'Electronics', 'Home'],
    'Stock_Units': [140, 35, 90, 25, 110, 80, 18],
    'Reorder_Level': [50, 40, 60, 45, 50, 50, 30]
}

# Tasks:
# 1. Create a DataFrame named `df` from `inventory_data`.
df = pd.DataFrame(inventory_data)

# 2. Write two pipeline functions to use with `.pipe()`:
#    - `flag_reorder(data)`: adds a boolean column `'Needs_Reorder'` where `Stock_Units < Reorder_Level`
#      and a `'Shortfall'` column equal to `(Reorder_Level - Stock_Units).clip(lower=0)`.
#    - `set_hub_index(data)`: sets `['Warehouse', 'Category']` as a sorted MultiIndex.
def flag_reorder(data):
    data = data.copy()
    data['Needs_Reorder'] = data['Stock_Units'] < data['Reorder_Level']
    data['Shortfall'] = (data['Reorder_Level'] - data['Stock_Units']).clip(lower=0)
    return data

def set_hub_index(data):
    return data.set_index(['Warehouse', 'Category']).sort_index()

# 3. Chain both functions onto `df` using `.pipe()` and store the result in `audit_df`,
#    then print `audit_df`.
audit_df = (
    df.pipe(flag_reorder)
      .pipe(set_hub_index)
)
print("MultiIndex Inventory Audit:\n", audit_df)

# 4. Use `.xs('Electronics', level='Category')` on `audit_df` to inspect Electronics stock
#    across all warehouses and print the slice.
electronics_slice = audit_df.xs('Electronics', level='Category')
print("\nElectronics Cross-Section Across Hubs:\n", electronics_slice)

MultiIndex Inventory Audit:
                        Stock_Units  Reorder_Level  Needs_Reorder  Shortfall
Warehouse Category                                                         
BLR_Hub   Apparel               35             40           True          5
          Electronics          140             50          False          0
          Home                  90             60          False          0
DEL_Hub   Electronics           80             50          False          0
          Home                  18             30           True         12
MUM_Hub   Apparel              110             50          False          0
          Electronics           25             45           True         20

Electronics Cross-Section Across Hubs:
            Stock_Units  Reorder_Level  Needs_Reorder  Shortfall
Warehouse                                                      
BLR_Hub            140             50          False          0
DEL_Hub             80             50          False          0
MUM_Hub             25             45           True         20
