class Merging:
    def twoArrayMerge(self,a,b,m,n): # a[] and b[] two arrays to merge, m and n size
        i = j = 0
        c = [] # C empty Array
        while i < m and j < n:
            if a[i] < b[j]:
                c.append(a[i])
                i += 1
            else:
                c.append(b[j])
                j += 1
        # copy remaining element form a[], where i point to last element of array
        while i < m:
            c.append(a[i])
            i += 1
        # copy remaining element form b[], where i point to last element of array
        while j < n:
           c.append(b[j])
           j +=1

        return c

if __name__ == "__main__":
    a = [2,10,18,20,23]
    b = [4,9,19,25]

    m = len(a)
    n = len(b)

    obj = Merging()
    merge = obj.twoArrayMerge(a,b,m,n)
    print(f"A = {a},B = {b}")
    print(f"C = {merge}")