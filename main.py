import os
import string

#sets the directory of data to /data
DATA_DIR = "data"

#tokenizes the result so they are all in the same format when spat out i guess
def tokenize(text):
    # lower case
    text = text.lower()

    # remove punctuation
    for char in string.punctuation:
        text = text.replace(char, " ")

    # split into words
    return text.split()

def build_index():
    index = {}
    #if the file is not a txt file, ignore it
    for filename in os.listdir(DATA_DIR):
        if not filename.endswith(".txt"):
            continue
        # joins the path of /data with the filename so it becomes /data/text.txt for example
        path = os.path.join(DATA_DIR, filename)

        with open(path, "r", encoding="utf-8") as file: # no idea
            words = tokenize(file.read()) #reads and then tokenizes the file

        for word in words: #this gives files with no index an index
            if word not in index:
                index[word] = {}

            if filename not in index[word]: #it makes the file name be 0 i dont understand why
                index[word][filename] = 0

            index[word][filename] += 1

    return index



def search(index, query):
    scores = {}
    words = tokenize(query) 

    for word in words:
        if word not in index:
            continue

        for filename, count in index[word].items():
            scores[filename] = scores.get(filename, 0) + count

    return sorted(scores.items(), key=lambda x: x[1], reverse=True)

def main():
    print("Building index...")
    index = build_index()

    while True:
        query = input("\nSearch (or 'exit'): ")
        if query == "exit":
            break

        results = search(index, query)

        if not results:
            print("No matches.")
            continue

        for filename, score in results:
            print(f"{filename} → score: {score}")

if __name__ == "__main__":
    main()
