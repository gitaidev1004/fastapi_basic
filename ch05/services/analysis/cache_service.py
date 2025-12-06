import hashlib
cache = {}
def get_cache_key(params: dict):
    key = hashlib.md5(str(params).encode()).hexdigest()
    return key
def set_cache(params: dict, result: dict):
    cache[get_cache_key(params)] = result
def get_cache(params: dict):
    return cache.get(get_cache_key(params))
