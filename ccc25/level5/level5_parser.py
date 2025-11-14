import math

paces_pos = [5,4,3,2,1]
paces_neg = [-5,-4,-3,-2,-1]

def parser(arr):
    result = []
    i = 0
    n = len(arr)

    while i < n:

        if arr[i] not in (1, -1):
            result.append(str(arr[i]))
            i += 1
            continue

        run_value = arr[i]
        paces = paces_pos if run_value == 1 else paces_neg

        start = i
        while i < n and arr[i] == run_value:
            i += 1
        length = i - start

        half = (length + 1) // 2
        seq = paces[:half]
        if length > 1:
            seq = seq + seq[-2::-1]

        result.extend(str(x) for x in seq)

    output = " ".join(result)
    print(output)
    return output

simple_input = [0,0,0,1,1,1,0,1,0,-1,-1,-1,-1,-1,-1,0]
complex_input = [ 0, -1, 0, 1, 1, 0, -1, 0, 0, 1, 0, -1, 0, 1, 0, 1, 0, -1, 0, 1, 1, 0, -1, 0]

# parser(simple_input)
# parser(complex_input)

parser([0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0])
parser([0, 1, 1, 1, 0, 0, 0, 0, 0, 0, -1, -1, -1])