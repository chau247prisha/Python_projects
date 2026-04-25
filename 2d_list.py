# fruits=["apple", "orange", "banana", "coconut"]
# vegetables=["celery", "carrots", "potatoes"]
# meats=["chicken", "fish", "turkey"]

groceries=[["apple", "orange", "banana", "coconut"], ["celery", "carrots", "potatoes"], ["chicken", "fish", "turkey"]]
# print(groceries)
# print(groceries[1])
# print(groceries[1][2])
# print(groceries[2][0])

for collection in groceries:
    #print(collection)
    for food in collection:
        print(food, end=" ")
    print()