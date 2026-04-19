from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key in self.cache:
            value = self.cache.pop(key)
            self.cache[key] = value  # key qayta qo'shish orqali oldingi joyini o'zgartiradi
            return value
        return -1

    def put(self, key, value):
        if key in self.cache:
            self.cache.pop(key)
        elif len(self.cache) >= self.capacity:
            self.cache.popitem(last=False)  # eng kam ishlatilgan elementni o'chiradi
        self.cache[key] = value
```

Kodni ishlatish uchun misol:
```python
cache = LRUCache(2)  # cache hajmi 2

cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # 1
cache.put(3, 3)  # eng kam ishlatilgan element (key=1) o'chiriladi
print(cache.get(2))  # -1, chunki key=2 o'chirilgan
cache.put(4, 4)  # eng kam ishlatilgan element (key=2) o'chiriladi
print(cache.get(1))  # -1, chunki key=1 o'chirilgan
print(cache.get(3))  # 3
print(cache.get(4))  # 4
