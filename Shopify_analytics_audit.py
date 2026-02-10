import pandas as pd
df= pd.read_csv('data_ecommerce_customer_churn.csv')

#Define the mapping 
kaggle_mapping = {
    'Category': 'PreferedOrderCat',
    'Review_Score': 'SatisfactionScore',
    'Customer_Status': 'MaritalStatus',
    'Shipping_Addresses': 'NumberOfAddress',
    'Customer_Complaints': 'Complain',
    'Last_Order_Date': 'DaySinceLastOrder',
    'Discount_Amount': 'CashbackAmount',
    'Is_Churned': 'Churn'
}

# Apply the rename
df.rename(columns=kaggle_mapping, inplace=True)

#check the results
print(df.columns)
df.head()