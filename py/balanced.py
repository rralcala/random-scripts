with open("file.txt") as f:
    for line in f:
        try:
            arr = list(map(int, line.strip().split(",")))
            
            # print(arr)
            i = 0
            l = 0
            r = sum(arr)
            for i, v in enumerate(arr):
                if l == r:
                    print([arr[0:i], arr[i:]])
                    break # Balanced point found, exit the loop
                l += v
                r -= v
        except ValueError:
                    continue