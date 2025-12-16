# set =  collection which is unordered, unindexed. No duplicate values

utensils = {"fork","spoon","knife"}
dishes = {"bowl","plate","knife"}

for x in utensils:
    print(x)

utensils.add("napkin")
utensils.remove("fork")
utensils.clear()
utensils.update(utensils)
dinner_table = utensils.union(dishes)
for x in dinner_table:
    print(x)
print(dishes.difference(utensils))
print(utensils.intersection(dishes))