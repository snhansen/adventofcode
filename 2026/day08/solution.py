from math import isqrt

# The string can be divided into segments corresponding to which
# step created the segment. At step n, the segment with indices 
#
#   len(seed) - 1 + (n-1)*n/2 < i <= len(seed) - 1 + n*(n+1)/2
#
# is created. The "parent segment" is located at indices
# satisfying
# 
#   n - 1 <= i < 2*n - 1
#
# A given index i is created at step
#
#   n = floor(sqrt(2*(i - len(seed) + 1)) // 2).
#
# The letter at index i is therefore
#
#   k = len(seed) - 1 + n*(n+1)//2 - pos
#
# positions from the end of its segment, and
# hence it must be created by the letter which is
# k positions from the beginning of the parent segment.
# That is,
# 
#  n - 1 + len(seed) - 1 + n*(n+1)//2 - pos

seed = "gwcsktvn"
pw_start = 1573 - 1
pw_length = 16


def previous_index(i):
    n = (isqrt(8*(i - len(seed) + 1) - 7) + 1) // 2
    return n - 1 + len(seed) - 1 + n*(n+1)//2 - i


def get_letter(i):
    while i > len(seed) - 1:
        i = previous_index(i)
    return seed[i]

    
def get_password(start, length):
    return "".join(get_letter(i) for i in range(start, start + length))
        

# Part 1
print(get_password(pw_start, pw_length))

# Part 2
print(get_password(100000000000000 + pw_start, pw_length))