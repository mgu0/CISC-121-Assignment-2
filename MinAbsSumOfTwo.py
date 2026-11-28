def solution(a):
    # sort the list in ascending order
    a.sort()

    # start at the first and last elements
    left = 0
    right = len(a) - 1

    # set the starting best result using the first and last elements
    best = abs(a[left] + a[right])

    # keep checking pairs until the left and right cross
    while left <= right:
        # calculate the sum of the current pair
        pair_sum = a[left] + a[right]

        # save the smallest absolute sum found so far
        best = min(best, abs(pair_sum))

        # return 0 immediately because it is the smallest solution
        if pair_sum == 0:
            return 0
        elif pair_sum < 0:
            # move left forward to increase the sum towards 0
            left += 1
        else:
            # move right backward to decrease the sum towards 0
            right -= 1

    # return the smallest absolute sum
    return best