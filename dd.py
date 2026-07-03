from functools import wraps 

def chumma(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"the a value is {args[0]}")
        print(f"the b value is {args[1]}")
        third = kwargs.get('my_dict')
        print(f"the dictonary is {third['value']}") 
        fun = func(*args, **kwargs)
        return fun + 100
    return wrapper

@chumma
def ice(a,b,my_dict):
    return (a + b) + my_dict["value"]
print(ice(4,5,my_dict={"value":10}))