from time import time
def time_taken(func):
    def calling_function(*args,**kwargs):
        start_time =time()
        result=func(*args,*kwargs)
        end_time=time()
        print(f'Time taken:{end_time - start_time} s')
        return result
    return  calling_function
@time_taken
def time_taken_using_generator():
    print("time to loop through the generator")
    for i in range(10000000):
        i*5

time_taken_using_generator()
print()
@time_taken
def time_taken_using_list():
    print('time to loop throught the list')
    for i in list(range(10000000)):
        i*5

time_taken_using_list()
print()