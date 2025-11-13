import numpy
import pandas as pd

import pandas as pd
import numpy as np

houses_day1 = pd.read_csv("Preview__houses_day1__first_20_rows_.csv")

#Task 1

#(head(5), tail(5) və sample(3) ilə datasetə bax.)
#
# # İlk 5 sətir
# print("🔹 İlk 5 sətir:")
# print(houses_day1.head(5))
#
# # Son 5 sətir
# print("\n🔹 Son 5 sətir:")
# print(houses_day1.tail(5))
#
# # Təsadüfi 3 sətir
# print("\n🔹 Təsadüfi 3 sətir:")
# print(houses_day1.sample(3))

#Task 2

#(info() nəticəsinə əsasən hansı sütunlarda boş dəyər var?)



# print("🔹 Dataset haqqında məlumat:")
# print(houses_day1.info())


#Task 3


# print("🔹 describe() nəticəsi:")
# print(houses_day1[["Area_m2", "Price_AZN"]].describe())
#
#
# print("\n🔹 Median dəyərləri:")
# print(houses_day1[["Area_m2", "Price_AZN"]].median())


#Task 4


# print("🔹 Dəyişmədən əvvəl:")
# print(houses_day1.dtypes)
#
# houses_day1["Price_AZN"] = pd.to_numeric(houses_day1["Price_AZN"], errors='coerce')
#
# print("\n🔹 Dəyişmədən sonra:")
# print(houses_day1.dtypes)
#

#Task 5

#
# sorted_prices = houses_day1.sort_values(by="Price_AZN", ascending=False)
#
#
# print(sorted_prices.head(10))



#Task 6

# print(houses_day1["District"].value_counts())


#Task 7

# rooms_counts = houses_day1["Rooms"].value_counts().sort_index()
# print(rooms_counts)


#Task 8
#Price_AZN üçün mean və median müqayisə et.

# mean_price = houses_day1["Price_AZN"].mean()
# median_price = houses_day1["Price_AZN"].median()
#
# print(f"Mean (ortalama): {mean_price}")
# print(f"Median (orta dəyər): {median_price}")


#Task 9

# mode_rooms = houses_day1["Rooms"].mode()[0]
# print(f"Rooms sütunu üçün mode (ən çox görünən): {mode_rooms}")
#
# variance_price = houses_day1["Price_AZN"].var()
# std_price = houses_day1["Price_AZN"].std()
#
# print(f"\nPrice_AZN üçün variance: {variance_price}")
# print(f"Price_AZN üçün std (standart sapma): {std_price}")


#Task 10
# subset = houses_day1[(houses_day1["Rooms"] >= 3) & (houses_day1["Area_m2"] >= 100)]
# mean_price_subset = subset["Price_AZN"].mean()
# print(mean_price_subset)

#Task 11
# district_stats = houses_day1.groupby("District")["Price_AZN"].agg(["mean","median","count"])
# print(district_stats)


#Task 12
# Q1 = houses_day1["Price_AZN"].quantile(0.25)
# Q3 = houses_day1["Price_AZN"].quantile(0.75)
# IQR = Q3 - Q1
#
#
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR
#
#
#
# print(f"Q1: {Q1}")
# print(f"Q3: {Q3}")
# print(f"IQR: {IQR}")
# print(f"Lower bound: {lower_bound}")
# print(f"Upper bound: {upper_bound}")

# filtered_df = houses_day1[(houses_day1["Price_AZN"] >= lower_bound) &
#                           (houses_day1["Price_AZN"] <= upper_bound)]


#Task 14

# top10_expensive = houses_day1.sort_values(by="Price_AZN", ascending=False).head(10)
# print("🔹 Top 10 ən bahalı evlər:")
# print(top10_expensive[["Area_m2","Rooms","District","Price_AZN","Floor"]])
#
#
# top10_cheap = houses_day1.sort_values(by="Price_AZN", ascending=True).head(10)
# print("\n🔹 Top 10 ən ucuz evlər:")
# print(top10_cheap[["Area_m2","Rooms","District","Price_AZN","Floor"]])

#Task 15
# rooms_median_price = houses_day1.groupby("Rooms")["Price_AZN"].median()
# print("🔹 Otaq sayına görə Price_AZN medianı:")
# print(rooms_median_price)


#Task 16


# houses_day1["ppm"] = np.where(
#     houses_day1["Area_m2"] > 0,
#     houses_day1["Price_AZN"] / houses_day1["Area_m2"],
#     np.nan
# )
#
# print(houses_day1[["Area_m2", "Price_AZN", "ppm"]].head())



#Task 17

# region_map = {
#     "Sabayil": "Prime",
#     "Yasamal": "Central",
#     "Nizami": "Central",
#     "Nasimi": "Central",
#     "Nerimanov": "Central",
#     "Khatai": "Outer",
#     "Binagadi": "Outer"
# }
#
#
# houses_day1["region"] = houses_day1["District"].map(region_map)
#
#
# region_medians = houses_day1.groupby("region")["Price_AZN"].median()
# print(region_medians)



#Task 18


# missing_price = houses_day1[houses_day1["Price_AZN"].isna()]
#
# print("🔹 Price_AZN NaN olan sətirlər:")
# print(missing_price)

#Task 19

# overall_median = houses_day1["Price_AZN"].median()
# print("Ümumi median:", overall_median)


#Task 20

# print("Shape:", houses_day1.shape)
#
#
# print("\nBoş dəyərlər (NaN count):")
# print(houses_day1.isna().sum())
#
#
# print("\nRəqəmsal sütunlar üçün describe():")
# print(houses_day1.describe())
#
#
# print("\nDistrict count:")
# print(houses_day1["District"].value_counts())
#
#
# mean_price = houses_day1["Price_AZN"].mean()
# median_price = houses_day1["Price_AZN"].median()
# print(f"\nOrta qiymət (mean): {mean_price:.2f}")
# print(f"Median qiymət: {median_price:.2f}")
#
#
# houses_day1["ppm"] = houses_day1["Price_AZN"] / houses_day1["Area_m2"]
# print("\nƏn bahalı 5 m² (ppm):")
# print(houses_day1.sort_values("ppm", ascending=False).head(5))
