import pandas as pd

df = pd.read_csv('Grocery_Inventory_and_Sales_Dataset.csv')

df['Unit_Price_Num'] = df['Unit_Price'].str.replace('$', '').astype(float)

df['總庫存價值'] = df['Stock_Quantity'] * df['Unit_Price_Num']

print("=== 1. 前五筆商品的總庫存價值 ===")
print(df[['Product_Name', '總庫存價值']].head(5))
print("-" * 30)


best_selling_index = df['Sales_Volume'].idxmax()
best_selling_product = df.loc[best_selling_index, 'Product_Name']
best_selling_volume = df.loc[best_selling_index, 'Sales_Volume']

print("=== 2. 最暢銷的商品 ===")
print(f"商品名稱：{best_selling_product} (總銷量: {best_selling_volume})")
print("-" * 30)


df['9折後收入'] = df['Sales_Volume'] * df['Unit_Price_Num'] * 0.9
total_revenue = df['9折後收入'].sum()

print("=== 3. 9折後的總收入 ===")
print(f"全部商品 9 折後的總收入為：${total_revenue:,.2f}")
print("-" * 30)


df = df.drop(columns=['Unit_Price_Num'])

df.to_csv('Grocery_Final_Result.csv', index=False)
