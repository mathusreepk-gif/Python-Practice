
import multiprocessing
from array import array


def process_chunk(chunk):

    squared = []
    even = []
    odd = []

    total = 0

    for i in chunk:

        squared.append(i * i)

        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)

        total += i

    return squared, even, odd, total



def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def binary_search(arr, target):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


if __name__ == "__main__":

    numbers = [
        12, 7, 25, 3, 18, 42, 11, 9, 30, 5,
        16, 21, 8, 14, 100, 35, 19, 6, 28, 10
    ]

    if not all(type(x) == int for x in numbers):
        print("Invalid data")

    elif len(numbers) == 0:
        print("Empty dataset")

    else:

        arr = array('i', numbers)

        if len(arr) % 4 != 0:
            print("Array cannot be divided equally")

        else:

            size = len(arr) // 4

            chunks = []

            for i in range(0, len(arr), size):
                chunks.append(list(arr[i:i + size]))

            with multiprocessing.Pool(4) as pool:

                results = pool.map(process_chunk, chunks)

            squared = []
            even = []
            odd = []
            chunk_sums = []

            for result in results:

                squared.extend(result[0])
                even.extend(result[1])
                odd.extend(result[2])
                chunk_sums.append(result[3])

            print("Total processes:", 4)

            print("Chunk sums:", *chunk_sums, sep=", ")

            print("Squared numbers:", squared)

            sorted_arr = merge_sort(list(arr))

            print("Sorted array:", sorted_arr)

            even = merge_sort(even)
            odd = merge_sort(odd)

            print("Even numbers:", even)
            print("Odd numbers:", odd)

          
            print("Minimum:", sorted_arr[0])
            print("Maximum:", sorted_arr[-1])

            total = sum(arr)

            print("Total sum:", total)
            print("Average:", total / len(arr))

            target = 25

            print("Search target:", target)

            index = binary_search(sorted_arr, target)

            if index != -1:
                print("Found at index:", index)
            else:
                print("Target not found")
                
            
            
        
