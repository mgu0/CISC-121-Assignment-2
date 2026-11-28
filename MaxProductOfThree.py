def solution(a):
    # sort the list in ascending order
    a.sort()

    # product of 3 largest numbers
    product1 = a[-1] * a[-2] * a[-3]
    # a second possible product in the case that the two smallest negative numbers multiplied produce a bigger positive, which is then multiplied by the biggest number
    product2 = a[0] * a[1] * a[-1]

    # return the biggest of the two products
    return max(product1, product2)