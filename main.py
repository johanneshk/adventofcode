import pandas as pd

def main():
    print("Hello from adventofcode!")
    with open("input_day_1.txt", 'r') as f:
        lines = f.readlines()

    numbers = []
    for line in lines:
        numbers.append(int(line.strip()))
    srs = pd.Series(numbers)
    top = srs.value_counts().index[:3]
    print(top[0]*top[1]*top[2])
    least = srs.value_counts().index[-3:]
    print(least[0]*least[1]*least[2])


if __name__ == "__main__":
    main()
