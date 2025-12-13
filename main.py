import sys;
from stats import count_words, count_characters, sort_characters;

def get_book_text():
    with open(sys.argv[1]) as f:
        # f is a file object
        file_contents = f.read()
        return file_contents;


def main():
    if(len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>");
        sys.exit(1);
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    text = get_book_text();
    count = count_words(text);
    print("----------- Word Count ----------")
    print(f"Found {count} total words");
    characters = count_characters(text);
    print("--------- Character Count -------")
    sorted_characters = sort_characters(characters);
    for char in sorted_characters:
        print(f"{char[0]}: {char[1]}");
    print("============= END ===============")
main();