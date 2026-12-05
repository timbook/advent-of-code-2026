import re
import itertools

lines = open('sample.txt', 'r').readlines()

def proc_line(line):
    line = line.strip()
    M = len(line)

    if len(set(line)) == 1:
        return 1

    if len(set(line)) == 2 and '?' in line:
        return 1

    for L in range(1, M):
        snippet = line[:L].replace('?', '.')

        snippet_re = ''
        counter = 0
        for char in snippet:
            if char == '.':
                counter += 1
                snippet_re += rf'\{counter}'
            else:
                snippet_re += char

        pattern = (snippet + (snippet_re * M))[:M]

        print(f"Trying to match {pattern} inside {line}")
        if re.match(pattern, line):
            return L

    return 99

for line in lines:
    print(f"{line.strip()} : {proc_line(line)}")
