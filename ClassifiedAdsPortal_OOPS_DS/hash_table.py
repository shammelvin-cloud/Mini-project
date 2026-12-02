"""Custom hash table using separate chaining to resolve collisions."""
class HashTable:
    def __init__(self, capacity=31):
        if capacity < 1: raise ValueError("Capacity must be positive")
        self.capacity=capacity
        self.buckets=[[] for _ in range(capacity)]
        self.size=0
    def hash_function(self,key):
        return hash(key) % self.capacity
    def insert(self,key,value):
        bucket=self.buckets[self.hash_function(key)]
        for i,(old_key,_) in enumerate(bucket):
            if old_key==key:
                bucket[i]=(key,value); return
        bucket.append((key,value)); self.size+=1
    def search(self,key):
        for old_key,value in self.buckets[self.hash_function(key)]:
            if old_key==key: return value
        return None
    def delete(self,key):
        bucket=self.buckets[self.hash_function(key)]
        for i,(old_key,_) in enumerate(bucket):
            if old_key==key:
                del bucket[i]; self.size-=1; return True
        return False
    def display(self):
        return {i:list(b) for i,b in enumerate(self.buckets) if b}
    def clear(self):
        self.buckets=[[] for _ in range(self.capacity)]; self.size=0
    def __len__(self): return self.size
