
import sys
filename = sys.argv[1]
tmpfile = sys.argv[2]
sq = "false"
l = False
linenum = 0 
buffer = []
while True:
    line = input()
    if line == ":q":
        break
    if line == ":sq":
        sq = "true"
        with open(tmpfile, "w") as f:
            for line in buffer:
                f.write(line + "\n")
        break
    if line == ":l":
        l = True
        print("")
    if l == False:
        buffer.append(line)
    if line == ":da":
        buffer.clear()
print(sq)