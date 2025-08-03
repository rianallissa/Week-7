from collections import Counter


def mean(numbers):
    """Return the mean of a list of numbers. Return 0 if empty."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def median(numbers):
    """Return the median of a list of numbers. Return 0 if empty."""
    n = len(numbers)
    if n == 0:
        return 0
    sortedNums = sorted(numbers)
    mid = n // 2
    if n % 2 == 1:
        return sortedNums[mid]
    else:
        return(sortedNums[mid-1] + sortedNums[mid]) / 2

def mode(numbers):
    """Return the mode of a list of numbers. Return 0 if empty. If multiple modes, return the smallest one."""
    if not numbers:
         return 0
    counts = Counter(numbers)
    maxCount = max(counts.values())
    modes = [num for num, count in counts.items() if count == maxCount]
    return min(modes)

def main():
    sampleList = [1, 2, 3, 4, 5, 5, 5, 6]

    print(f"List: {sampleList}")
    print(f"Mean: {mean(sampleList)}")
    print(f"Median: {median(sampleList)}")
    print(f"Mode: {mode(sampleList)}")

if __name__ == "__main__":
    main()
