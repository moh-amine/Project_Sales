import numpy as np

def generate_random_sales(min_val,max_val,size):
    ''' generate a array of random integer betwen min and max '''
    return np.random.randint(min_val,max_val+1,size)