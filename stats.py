def count_words(text):
    words = text.split()
    return len(words);

def count_characters(text):
    characters = {}
    for char in text.lower():
        if(char.isalpha()):
            if(characters.get(char)):
                characters[char] += 1
            else:
                characters[char] = 1
    return characters;

def sort_on(items):
    return items[1]

def sort_characters(characters):
    list = sorted(characters.items(), key=sort_on, reverse=True)
    return list;