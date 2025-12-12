def rotate(num, dir, rot):
    crossed = rot // 100
    partial = rot % 100
    if num != 0:
        if dir == 'L' and num - partial <= 0:
            crossed += 1
        elif dir == 'R' and num + partial >= 100:
            crossed += 1
    partial = -partial if dir == 'L' else partial
    new_pos = (num + partial) % 100 
    return (crossed, new_pos)

def main():
    num_occurrences = 0
    curr = 50
    f = open('./input.txt', 'r')
    for line in f:
        dir, rot = line[0], int(line[1:])
        rotation = rotate(curr, dir, rot)
        curr = rotation[1]
        num_occurrences += rotation[0]
    print(num_occurrences)

if __name__ == '__main__':
    main()
