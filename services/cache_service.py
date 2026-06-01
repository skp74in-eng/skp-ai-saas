from cachetools import TTLCache


cache = TTLCache(maxsize=1000, ttl=300)


class CacheService:

    @staticmethod
    def set(key, value):
        cache[key] = value

    @staticmethod
    def get(key):
        return cache.get(key)

    @staticmethod
    def delete(key):

        if key in cache:
            del cache[key]