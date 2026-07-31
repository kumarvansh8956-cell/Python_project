import pandas as p
import numpy as n
import Read_and_exploration as re
 
df = re.read_Data("amazon.csv")
print( ' the providing datset is :--- ','\n','\n','\n')
print(df)
re.explorating(df)

""" The Dataset Cleaning and Organizing Phase """

# seeing for improper Data
ignore_columns = [
    "review_content",
    "about_product",
    "product_link",
    "img_link",
    "review_title",
    "review_id"
]

for c in df.columns:
  if c in ignore_columns:
        continue
  print("=" * 80)
  print(f"Column : {c}")
  print("=" * 80)

  print(df[c].head())

  print("\nUnique Values:")
  print(df[c].unique())


# Handling  improper data found in this dataset but all data is str and we need int

'''
The improper data in the dataset:

column_name                  |            improper data 
-----------------------------|-------------------------------
'actual_price'               |            , and ₹
'discounted_price'           |             , and ₹
'rating_count                |                ,
rating                       |                |
discount_percentage          |                %

''' 
col_with_impro = ['actual_price','discounted_price','rating_count','rating', 'discount_percentage']
impro = [",","|","%","₹"]

for c in col_with_impro:
    for i in impro:
        df[c] = df[c].str.replace(i,"", regex= False)
        

print( '-------------------------------------------------','\n',
df[col_with_impro].head(10))

# Replace empty strings with NaN

df[col_with_impro] = df[col_with_impro].replace("", n.nan)


for c in col_with_impro:
  df[c] = p.to_numeric(df[c].astype(float))

print("="*60)
print(df.dtypes)


# extracting the main category and storing it in main_category column

df['Main_Category'] = df['category'].str.split("|").str[0]
df['Main_Name'] = df['product_name'].str.split("|").str[0]

print(df["Main_Category"])

print(df['Main_Name'])


# check for NaN 
print(df.isnull().sum())

print('\\\\\\'*70)

print(df[df['rating_count'].isnull() == True])

"""
Observation-

282  B0B94JPY2N  Amazon Brand - Solimo 65W Fast Charging Braide...  ...  https://www.amazon.in/Amazon-Brand-Charging-Su...  Computers&Accessories
324  B0BQRJ3C47  REDTECH USB-C to Lightning Cable 3.3FT, [Apple...  ...  https://www.amazon.in/REDTECH-Lightning-Certif...  Computers&Accessories

those two are NaN in the Dataset



"""
df.dropna(subset=["rating_count"], inplace= True)

df.dropna(subset=["rating"], inplace= True)
print(' recheck ')
print(df.isnull().sum())

# checking for duplicate values

print(df.duplicated().sum())

print('='*120)
print(" /\ "*10+'STATUS OF THE DATASET'+" /\ "*10)
print('='*120)
re.explorating(df)


"""

___/-/-/-/-/-/-/-/-/-/-|  Analysis phase  |-\-\-\-\-\-\-\-\-\-\-\-\-\___

columns name 

['product_id', 'product_name', 'category', 'discounted_price', 'actual_price',
 'discount_percentage', 'rating', 'rating_count', 'about_product', 'user_id',
  'user_name', 'review_id', 'review_title', 'review_content', 'img_link',
    'product_link', 'Main_Category', 'Main_Name'] 

"""
print('\n',' /-/-/-/-/-/-/-/-/-/-|  Analsis phase  |-\-\-\-\-\-\-\-\-\-\-\-\-\-\-\ ', '\n')

print(df.columns.tolist(),'\n')

# How many products are there in each main category?


s = df['Main_Category'].unique().tolist()

print(f'the providing the dataset have total {len(s)}. thay are :- ')


for q in df['Main_Category'].unique():
    print(q, '\n')

# Which category has the highest average rating?
print('='*30)
c_r = df.groupby('Main_Category')['rating'].mean()
print('category with the highest average rating is...')
print(f'{c_r.idxmax()} with {c_r.max()} rating')

# Which category has the highest average discount?
print('='*30)

c_d = df.groupby('Main_Category')['discount_percentage'].mean()
print('category with the highest average discount is...')
print(f'{c_d.idxmax()} with {c_d.max()}% discount  ')

# Which category has the most reviews?
print('='*30)
c_rv = df.groupby('Main_Category')['rating_count'].mean()
print('category with the highest average reviews is...')
print(f'{c_rv.idxmax()} with {c_rv.max()} reviews  ')

# What is the average actual price?
print('='*30)
print(f" Avrage actual price is {df["actual_price"].mean()}")

# What is the average discounted price?
print('='*30)

print(f' the avrage dicount price is {df['discounted_price'].mean()}')
# Which product has the highest discount?
print('='*30)

p_d = df.groupby('Main_Name')['discount_percentage'].max()

print(f' the highest discount is "{p_d.idxmax()}" with {p_d.max()}% discount')
# Which product has the highest rating?
print('='*30)
p_r = df.groupby('Main_Name')['rating'].max()
print(f' the highest rating product is "{p_r.idxmax()}" with {p_r.max()}')
# Which product has the highest number of ratings?
print('='*30)
p_rv = df.groupby('Main_Name')['rating_count'].max()
print(f' the highest number of rating product is "{p_rv.idxmax()}" with {p_rv.max()} reviews')
# Top 10 cheapest products.
print('='*30)

che_pro = df.groupby('Main_Name')["actual_price"].min().sort_values(ascending= True).head(10)

print( " the top 10 cheapest products on the based actual price")
print(che_pro)


# Does a higher discount lead to higher ratings?
print('='*30)
# Create discount ranges
bins = [0, 20, 40, 60, 80, 100]

# Give names to each range
labels = ['0-20%', '20-40%', '40-60%', '60-80%', '80-100%']

# Create a new column
df['Discount Range'] = p.cut(df['discount_percentage'],
                              bins=bins,
                              labels=labels,
                              include_lowest=True)

print(df["Discount Range"])

print( "checking the patter to determine the relation between discount and rating")

summ1 = df.groupby("Discount Range").agg(
    avg = ("rating", "mean"),
    add = ("rating", "sum"),
    cou = ("rating", "count"),

)

print(" the corration")
print(df['discount_percentage'].corr(df['rating']))
print("summary")
print(summ1)
"""
Answer
Correlation analysis produced a coefficient of -0.156, indicating a weak negative relationship between discount percentage and product ratings.
Group-wise analysis also showed that products with higher discounts generally have slightly lower average ratings.
Therefore, there is no strong evidence that larger discounts lead to higher ratings. 
If anything, products with very high discounts tend to have marginally lower ratings.

"""
# conclude :-  I showing the increment in discount slightly drop the rating

# Does a higher price lead to better ratings?

print('='*30)
print(" relation between price and rating")

# Create discount ranges
bins2 = [0, 20000, 40000, 60000, 80000]

# Give names to each range
labels2 = ['0-20000', '20000-40000', '40000-60000', '60000-80000']

# Create a new column
df['Discounted price Range'] = p.cut(df['discounted_price'],
                              bins=bins2,
                              labels=labels2,
                              include_lowest=True)


summ2 = df.groupby("Discounted price Range").agg(
    avg = ("rating", "mean"),
    add = ("rating", "sum"),
    cou = ("rating", "count"),

)
print(summ2)
print(" corralation ")
print(df['discounted_price'].corr(df['rating']))


"""
Observation:

Based on the analysis, there is a slight positive relationship between discounted price and product rating. As the discounted price increases, the average rating also increases marginally.

However, this conclusion should be interpreted with caution because the number of products in the higher price ranges is very small (41, 8, and 2 products compared to 1411 in the lowest price range). 
Therefore, the observed increase in ratings may not represent the overall population of expensive products.


"""

# Which category gives the biggest discount but still has high ratings?
print('='*30)

print("category gives the biggest discount but still has high ratings")

Summm = df.groupby("Main_Category").agg(
    Avg_discount =( "discount_percentage", 'mean' ),
    avg_rate = ("rating", "mean")
)
print(Summm.sort_values("Avg_discount", ascending=False))

'''
observation-
the category "HomeImprovement" with highest average discount 57.500000 and highest average  4.250000

'''

# Which products are overpriced?
print('='*30)
print("overpriced product")
Summ = df.groupby("Main_Name").agg(
    Avg_price =( "discounted_price", 'mean' ),
    avg_rate = ("rating", "mean"),
    avg_review = ("rating_count", "mean")
)
print(Summ.sort_values("avg_rate" ,ascending= True).head(25))

'''
Observation:
 Although the Khaitan ORFin Fan Heater has a lower average rating (2.0), it is based on only 2 reviews, making the rating less reliable.
In contrast, the PTron Force X10 Bluetooth Calling product has an average rating of 3.3 from around 4,415 reviews, making its rating 
a much more trustworthy representation of customer opinion.

'''


# Which category has the most expensive products?
print('='*30)

print("category has the most expensive products")

pr = df.groupby("Main_Category").agg(
    avg_d_price = ("discounted_price", 'mean'),
    avg_a_price = ("actual_price", 'mean')

)
print(pr.sort_values("avg_a_price",ascending= False))
print(pr.sort_values("avg_d_price",ascending= False))
'''
Observation: The Electronics category has the highest average actual price (₹10,127.31) and the highest average discounted price (₹5,965.89) among all product categories. 
This indicates that electronic products are generally the most expensive items in the dataset, even after discounts.

'''
# Which category has the cheapest products?
print('='*30)
print("category has the cheapest products")

print(pr.sort_values("avg_a_price",ascending= True))

"""
Observation:
 The Toy&Game category has the cheapest product with 150.000000 actual price and 150.000000 discounted price among the all category

"""


# Find products with:
#   * High rating
#   * Low price
print('='*30)

print( "product with highest rating and lowest price")

Summ3 = df.groupby("Main_Name").agg(
    Avg_price =( "discounted_price", 'mean' ),
    avg_rate = ("rating", "mean"),
    avg_review = ("rating_count", "mean")
)
    
print(Summ3.sort_values("avg_rate" ,ascending= False).head(25))

'''
Observation: 
Although the Syncwire LTG to USB Cable has a perfect average rating of 5.0, it is based on only 5 customer reviews, making the rating less reliable. In comparison, 
the Instant Pot Air Fryer has a slightly lower average rating (4.8) but is supported by 3,964 reviews, making it a more trustworthy indicator of overall customer satisfaction.

'''


# Find products with:
#   *High price
#   *Low rating
print('='*30)
print( "product with lowest rating and highest price")

bad_expensive = Summ3[
    (Summ3["Avg_price"] >= 1000) &
    (Summ3["avg_rate"] <= 3.5)
]

print(bad_expensive.sort_values("Avg_price", ascending=False))

'''
Observation:
 Among the expensive products with relatively low ratings, the HP Deskjet 2331 Printer and Canon PIXMA MG2577s Printer stand out because their
 average ratings (3.5 and 3.4) are based on 21,762 and 12,185 customer reviews, respectively. The large number of reviews makes these ratings highly reliable,
 indicating that these products received only moderate customer satisfaction despite being relatively expensive.

'''
# Which categories contain the most premium products?
print('='*30)

print("categories contain the most premium product")

threshold = df["discounted_price"].quantile(0.75)

premium = df[df["discounted_price"] >= threshold]

print(premium["Main_Category"].value_counts())

'''
Observation:

Main_Category
Electronics              205
Home&Kitchen             153
Computers&Accessories     23
Car&Motorbike              1


'''

# Average discount percentage per category.
print('='*30)

print(df.groupby("Main_Category")['discount_percentage'].mean())

'''
Observation:
Main_Category
Car&Motorbike            42.000000
Computers&Accessories    53.920177
Electronics              50.828897
Health&PersonalCare      53.000000
Home&Kitchen             40.174497
HomeImprovement          57.500000
MusicalInstruments       46.000000
OfficeProducts           12.354839
Toys&Games                0.000000

'''

# Which products should Amazon promote?
print('='*30)
print(" Amazon could promote the hidden gems because they have potential to improve the profit significantly")


# Which products are "hidden gems"?
print('='*30)

recommended = df[
    (df["discounted_price"] < 3000) &
    (df["rating"] >= 4.3) &
    (df["rating_count"].between(200, 1000))
]

recommended = recommended.sort_values(
    by=["rating", "rating_count"],
    ascending=False
)

print(recommended[
    ["product_name",
     "Main_Name",
     "discounted_price",
     "rating",
     "rating_count"]
])

"""
Recommendation:
 Rather than spending marketing resources on products that are already popular,
Amazon could prioritize budget-friendly products with strong customer ratings and moderate review counts. 

These products have demonstrated quality but may not yet have reached a wide audience, making them good candidates for
promotion to increase visibility and sales.


"""


# Which products look suspicious?
print('='*30)

print("High discount + low rating")
gh = df[
    (df["discount_percentage"] > 70) &
    (df["rating"] < 3)
]

print(gh['Main_Name'])

print('Expensive + low rating')
ei = df[
    (df["discounted_price"] > 10000) &
    (df["rating"] < 3)
]
print(ei['Main_Name'])

print('Perfect rating but very few reviews')
pr = df[
    (df["rating"] >= 4.8) &
    (df["rating_count"] < 20)
]
print(pr['Main_Name'])
# Which category needs improvement?
print('='*30)

imp = df.groupby("Main_Category").agg(
    Avg_rate = ("rating","mean"),
    Total_reviews = ("rating_count", "sum")


)
print("these following categories")
print(imp.sort_values(
    by=["Avg_rate", "Total_reviews"],
    ascending=[True, False]
))
'''

Recommendation:
Electronics appear to offer the greatest opportunity for improvement. Although the category already has strong customer demand, its average rating is lower than several other categories.
Even a modest increase in customer satisfaction could have a significant business impact because of the category's massive customer engagement.
'''

# Which category earns customer trust?
print('='*30)
print(imp.sort_values(
    by=["Avg_rate", "Total_reviews"],
    ascending=[False, False]))
imp["Trust_score"] = imp["Avg_rate"] + n.log(imp["Total_reviews"])
print(imp.sort_values("Trust_score", ascending=False))
"""
Categories with consistently high average ratings and a large volume of customer reviews have likely earned greater customer trust.
A high rating reflects customer satisfaction, while a large number of reviews indicates that many customers share that positive experience.

Observation:
Computers&Accessories and Electronics high trust score indicate that they are stronger candidates in customers trusts

"""
# Which products are popular despite small discounts?
print('='*30)

popular = df.groupby("Main_Name").agg(
    Avg_discount=("discount_percentage", "mean"),
    Total_reviews=("rating_count", "sum"),
    Avg_rating=("rating", "mean")
)

print(popular.sort_values(
    by=["Avg_discount", "Total_reviews"],
    ascending=[True, False]
))

# Which categories rely on discounts?
print('='*30)

R_d = df.groupby("Main_Category").agg(
    Avg_discount = ("discount_percentage",'mean'),
    Avg_rate = ("rating",'mean'),
    review = ("rating_count", 'sum')

)

print(R_d.sort_values(by="Avg_discount",
    ascending=False))

print(R_d.corr(numeric_only=True))

"""
Observation: 
A moderate negative correlation (-0.48) exists between average discount and average rating, suggesting categories with larger discounts tend to have slightly lower customer ratings. However, the relationship is not strong enough to conclude that discounts reduce customer satisfaction.

The correlation between average discount and total reviews (0.33) is weakly positive. This indicates that discounted categories may receive slightly more customer engagement, but discounts alone do not appear to drive popularity.
 
The correlation between average rating and total reviews (0.02) is nearly zero, suggesting that customer satisfaction is largely independent of the volume of reviews at the category level.


"""


# Which products probably sell well?

print('='*30)
"""
Limitation:
This analysis estimates product popularity using review count and ratings because
actual sales data is unavailable. Therefore, conclusions about sales performance
should be interpreted as likely trends rather than confirmed sales figures.

"""

print('''
Limitation:
This analysis estimates product popularity using review count and ratings because
actual sales data is unavailable. Therefore, conclusions about sales performance
should be interpreted as likely trends rather than confirmed sales figures.

'''
)

"""
Possibility of high sells Based on available data, products with:

       High review counts
       High ratings
       Attractive discounts
       Consistently positive customer feedback

are the strongest candidates for good sales performance.

"""


P_d = df.groupby("Main_Name").agg(
    Avg_discount = ("discount_percentage",'mean'),
    Avg_rate = ("rating",'mean'),
    review = ("rating_count", 'sum')

)

print(P_d.sort_values(
    by=["Avg_rate", "review", "Avg_discount"],
    ascending=[False, False, False]
))

"""
Future Improvement: This dataset contains customer review text (review_content). Future analysis could apply sentiment analysis to classify reviews as positive, neutral, or negative.
 Combining sentiment scores with ratings, review counts, and discounts would provide a more comprehensive measure of customer satisfaction and product performance.

"""
# Create a value-for-money score

print('='*30)

df['Value_score'] =  (df['rating']*100)/n.log(df['discounted_price'])

print(df.groupby("Main_Category")["Value_score"].mean())