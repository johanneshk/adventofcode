import numpy as np
from tqdm import tqdm

seed =  "tqwjdmvk"
password_start = 1622
password_length =  16
password = seed

n = 1
while len(password) < password_start + password_length:
    password += password[(n-1):(n-1)+n][::-1]
    n += 1

print(password[password_start-1:password_start-1+password_length])

# part 2
# n-th step: add substring from position n:n+n reversed
# 8 possible characters
# seed =  "abcde"
# password_start = 100000000000000+1622
# password_length =  16
# password = seed
# seed =  "tqwjdmvk"
# #password_start = 1622
# password_start = 10
# password_length =  16
password = seed

char_index = {seed[i]: i for i in range(len(seed))}

seed_length = len(seed)
seed_vector = np.array(range(seed_length))
def triang(n):
    return int(n*(n+1)/2)

def reverse_triang(n):
    return (np.sqrt(8*n+1)-1)/2

# def build_transformation_matrix(seed_length, n):
#     a = np.identity(seed_length+triang(n-1))
#     b = np.rot90(np.identity(n))
#     z1 = np.zeros((n,n-1))
#     z2 = np.zeros((n,(seed_length+triang(n-1))-(n + n -1)))
#     z = np.concat([z1, b, z2], axis=1)
#     res = np.concat([a,z])
#     return res

def vector_to_password(vector):
    return ''.join((seed[int(i)] for i in vector))

# res = seed_vector
# size=triang(int(reverse_triang(password_start+password_length))+1)
# m = build_transformation_matrix(seed_length, size)
# for i in tqdm(range(size-1)):
# #for i in range(size-1):
#     n = size-i-1
#     m = np.matmul(m, build_transformation_matrix(seed_length, n))


# res_vector = np.matmul(m, seed_vector)
# print(vector_to_password(res_vector)[password_start-1:password_start-1+password_length])

# m1 = build_transformation_matrix(seed_length, 1)
# m2 = build_transformation_matrix(seed_length, 2)
# m3 = build_transformation_matrix(seed_length, 3)

# m= np.matmul(m2,m1)
# res = np.matmul(m, seed_vector)

# print(vector_to_password(res))

# password = seed
seed =  "tqwjdmvk"
password_start = 100000000000000+1622
password_length =  16

def get_previous_pos(seed, position):
    n_chunk = int(np.ceil(reverse_triang(position-len(seed))))
    chunk_begin = len(seed) + triang(n_chunk-1) +1
    chunk_offset = position-chunk_begin

    #print(n_chunk, chunk_begin, chunk_offset, - (triang(n_chunk-1)+chunk_offset))
    return 2* n_chunk - (chunk_offset +1)

def source_char_for_position(seed, position):
    # compute the character for a given position
    # in which step was it written?
    while position > len(seed):
        position = get_previous_pos(seed, position)
    return(position)

result = []
for i in range(password_length):
    result.append(source_char_for_position(seed, password_start+i)-1)
print(vector_to_password(result))


