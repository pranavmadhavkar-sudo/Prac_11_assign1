import matplotlib.pyplot as plt
import pandas as pd

# Creating sample data (You can replace this with pd.read_csv('your_file.csv'))
data = {
    'month_number': [1, 2, 3, 4, 5, 6],
    'facecream': [2500, 2630, 2140, 3400, 3600, 2760],
    'facewash': [1500, 1200, 1340, 1130, 1740, 1555],
    'toothpaste': [5200, 5100, 4550, 5870, 4560, 4890],
    'bathingsoap': [9200, 6100, 9550, 8870, 7760, 7490],
    'total_profit': [211000, 183300, 224700, 222700, 209600, 201400]
}
df = pd.DataFrame(data)

# a) Total profit of all months (Line Plot)
plt.figure(figsize=(8, 4))
plt.plot(df['month_number'], df['total_profit'], marker='o', color='b', label='Profit')
plt.title('Total Profit Per Month')
plt.xlabel('Month Number')
plt.ylabel('Profit')
plt.show()

# b) All product sales (Multiline Plot)
plt.figure(figsize=(8, 4))
plt.plot(df['month_number'], df['facecream'], label='Face Cream', marker='o')
plt.plot(df['month_number'], df['facewash'], label='Face Wash', marker='o')
plt.plot(df['month_number'], df['toothpaste'], label='Toothpaste', marker='o')
plt.title('Product Sales Data')
plt.legend()
plt.show()

# c) Face Cream vs Face Wash (Bar Chart)
plt.figure(figsize=(8, 4))
plt.bar(df['month_number'] - 0.2, df['facecream'], width=0.4, label='Face Cream', align='center')
plt.bar(df['month_number'] + 0.2, df['facewash'], width=0.4, label='Face Wash', align='center')
plt.title('Facial Care Sales Comparison')
plt.legend()
plt.show()

# d) Total sale for last year per product (Pie Chart)
labels = ['FaceCream', 'FaceWash', 'ToothPaste', 'BathingSoap']
sales_data = [df['facecream'].sum(), df['facewash'].sum(), df['toothpaste'].sum(), df['bathingsoap'].sum()]
plt.pie(sales_data, labels=labels, autopct='%1.1f%%')
plt.title('Total Annual Sales Distribution')
plt.show()