with open(notes.txt, w) as f:   # create or overwrite
    f.write(firstn)

with open(notes.txt, a) as f:   # add to the end
    f.write(secondn)

with open(notes.txt) as f:        # read is the default
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
