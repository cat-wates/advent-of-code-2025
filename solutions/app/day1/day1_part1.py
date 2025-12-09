# Proposed solution:
# - Dial starts at position 50
# - We want the number of times the dial is left pointing at 0 after any rotation in the sequence
# - Turning the dial left from 0 one click makes it point at 99
# - Turning the dial right from 99 one click makes it point at 0

# 1. Read the input file
# 2. Initialize dial position and counter
# 3. For each turn in the input, split the direction and clicks into two variables
# 4. Update the dial position based on the direction and clicks



def main():
    with open("day1.txt", "r") as turns:
        l = [line.rstrip() for line in turns]

    dial_position = 50
    zero_count = 0

    for turn in l:
        direction, clicks = split_char_num(turn)
        clicks = int(clicks)

        if direction == "L":
            dial_position = (dial_position - clicks) % 100
        elif direction == "R":
            dial_position = (dial_position + clicks) % 100

        if dial_position == 0:
            zero_count += 1

    print(zero_count)

def split_char_num(s):
    for index, letter in enumerate(s, 0):
        if letter.isdigit():
            return [s[:index],s[index:]]
    return None

if __name__ == "__main__":
    main()