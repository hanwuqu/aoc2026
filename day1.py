import numpy as np
import os
from collections import Counter

day1_lst = np.loadtxt('day1_data.txt')

day1_top_three = Counter(day1_lst).most_common(3)
product_top = 1
for i in day1_top_three:
    product_top = product_top * i[0]
print(product_top)
least_common = [item for item, count in Counter(day1_lst).most_common()[-3:]]
product_least = 1
for i in least_common:
    product_least = product_least * i
print(product_least)
