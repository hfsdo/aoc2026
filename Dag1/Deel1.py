
counter = {}

with open("Dag1/input.txt", "r") as file:
    for line in file:
        iLine = int(line)
        if not iLine in counter:
            counter[iLine] = 0
        counter[iLine] += 1

first = max(counter, key=counter.get)
counter[first] = 0
second = max(counter, key=counter.get)
counter[second] = 0
third = max(counter, key=counter.get)

print(f"first: {first}, second: {second}, third: {third}, total: {first*second*third}")