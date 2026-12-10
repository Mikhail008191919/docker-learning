with open("/home/filedir/text.txt") as source:
    text = source.read()

with open("/home/otherfiledir/text.txt", "w") as destination:
    destination.write(text)
