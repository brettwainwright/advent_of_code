

def solve(values: list[int]) -> None:
    unique_values: set[int] = set(sorted(values))

    frequency: dict[int, list[int]] = {}

    for i in unique_values:
        count: int = values.count(i)
        
        if count not in frequency:
            frequency[count] = [i]

        elif count in frequency:
            frequency[count].append(i)

    # true = descending order & false = ascending order
    modes: list[int] = sorted(frequency.keys(), reverse=False)
    print(modes)

    top_three: list[int] = []
    for i in modes:        
        if len(top_three) < 3:
            k: list[int] = frequency.get(i)
            print(k)
            top_three.extend(k)
        
    print(top_three)
    print(top_three[0]*top_three[1]*top_three[2])

if __name__ == '__main__':
    example_values: list[int] = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]

    actual_values: list[int]= []
    with open(file='input.txt', mode='r') as f:
        for i in f.readlines():
            actual_values.append(int(i))

    solve(values=actual_values)





