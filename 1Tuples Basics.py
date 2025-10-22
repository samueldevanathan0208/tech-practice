fruits = ("apple", "banana", "cherry", "mango", "banana")

#1. print( len(fruits))

#2. print( fruits.index("banana"))


#3. try:
#     fruits[2] = "grape"
# except TypeError as e:
#     print("Error:", e)
#     print("Reason: Tuples are immutable, so their elements cannot be changed.")


#4. fruits_list = list(fruits)
# fruits_list[2] = "grape"
# fruits = tuple(fruits_list)
# print(fruits)
