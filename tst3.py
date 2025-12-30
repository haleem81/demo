file_path = r"C:\Users\ACER\OneDrive\Desktop\Hello_world.txt"

with open(file_path, "r") as file:
    content = file.read().splitlines()  # same as readlines() but removes \n
print(content)
if len(content) >= 5:
    words = content[4].split()
    if len(words) >= 5:
        fifth_word = words[4]
        print("5th word:", fifth_word)
        print("Length:", len(fifth_word))






with open(file_path, "r") as file:
    lines = file.readlines()

print(lines)

if len(lines) >= 5:
    fifth_line = lines[4].strip()
    words = fifth_line.split()

    print(fifth_line)
    print(words)

    if len(words) >=5 :
        fifth_word = words[4]
        print("5th word:",fifth_word)
        print("lenght of word:",len(fifth_word))
    else:
        print("The 5th line has fewer than 5 words.")
else:
    print("The file has fewer than 5 lines.")


print("NEXT")

with open(file_path, "r") as file :
    for i, lines in enumerate(file, start=1):
        if i == 5:
            words = lines.strip().split()
            if len(words) >= 5:
                fifth_word = words[4]
                print("5th word:", fifth_word)
                print("Length:", len(fifth_word))
            else:
                print("5th line has fewer than 5 words.")
            break
