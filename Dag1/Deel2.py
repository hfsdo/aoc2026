
counter = {}
lines = 0

with open("Dag1/input.txt", "r") as file:
    for line in file:
        lines+=1
        iLine = int(line)
        if not iLine in counter:
            counter[iLine] = 0
        counter[iLine] += 1

first = min(counter, key=counter.get)
counter[first] = lines
second = min(counter, key=counter.get)
counter[second] = lines
third = min(counter, key=counter.get)

print(f"first: {first}, second: {second}, third: {third}, total: {first*second*third}")