f = open("input2.txt")

input = f.read()

# input = 'L68 L30 R48 L5 R60 L55 L1 L99 R14 L82'
parts = input.split()
print(parts)

zero_count = 0
state = 50

for part in parts:
    # print("-----------")
    num = int(part[1:])
    direction = part[0]
    full = num // 100
    zero_count += full
    rest = num % 100

    # print(f"part: ${part}")
    if direction == "L":
        # print("Left")
        # print(f"${state} - ${num}")
        if state > 0 and (state - rest) <= 0 :
            zero_count +=1
        state = (state - rest) % 100
        # state = state - num
        # if state < 0:
        #     state = 100 + state
        #     zero_count = zero_count + 1
        # elif state == 0:
        #     zero_count = zero_count + 1
            
    elif direction == "R":

        if state > 0 and (state + rest) >= 100 :
            zero_count += 1
        state = (state + rest) % 100
        # print("Right")
        # print(f"${state} + ${num}")
        # state = state + num
        # if state == 0:
        #     zero_count = zero_count + 1
        # if state > 99:
        #     state = 0 + (state - 100)
        #     zero_count = zero_count + 1
        # elif state == 0:
        #     zero_count = zero_count + 1

    # if state == 0:
    #     zero_count = zero_count + 1
    print(state)

print(zero_count)
