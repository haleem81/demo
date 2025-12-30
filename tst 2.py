import time
def timer(fn):
    def wrapper(*args, **kwargs):
        t0 = time.time()
        res = fn(*args, **kwargs)
        print(f"{fn.__name__} took {time.time()-t0:.6f}s")
        return res
    return wrapper

@timer
def foo(n): return sum(range(n))
