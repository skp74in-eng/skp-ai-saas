from cachetools import TTLCache


cache = TTLCache(maxsize=1000, ttl=300)


def set_cache(key, value):
    cache[key] = value



def get_cache(key):
    return cache.get(key)