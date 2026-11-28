def solution(a):
    # sort list in ascending order
    a.sort()

    # loops through all triplets of consecutive numbers
    for i in range(len(a) - 2):
        # checks if the two smaller numbers add up to more than the largest
        if a[i] + a[i + 1] > a[i + 2]:
            # returns 1 if there is a triangle
            return 1

    # returns 0 by default if there are no triangles
    return 0

