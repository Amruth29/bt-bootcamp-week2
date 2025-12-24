class Cache:
    MAX_CAPACITY = 0

    @staticmethod
    def get_max_capacity():
        if Cache.MAX_CAPACITY == 0:
            Cache.MAX_CAPACITY = int(input("Enter MAX_CAPACITY: "))
        return Cache.MAX_CAPACITY
	