from hash_table import HashTable
table=HashTable(5)
table.insert(101,"Laptop ad")
table.insert(106,"Bicycle ad") # same bucket as 101: collision demonstration
table.insert(202,"Book ad")
print("Buckets:",table.display())
print("Search 106:",table.search(106))
print("Delete 101:",table.delete(101))
print("Search 101:",table.search(101))
print("Items remaining:",len(table))
