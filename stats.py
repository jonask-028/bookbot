def count_words(text: str) -> int:
    words = text.split()
    return len(words)
  
def count_characters(text: str) -> dict[str,int]:
    characters = {}
    for character in text.lower():
        try:
            characters[character] += 1
        except KeyError:
            characters[character] = 1
        
    return characters

def sort_on(character: tuple[str,int]) -> int:
    return character[1]

def chars_dict_to_sorted_list(char_dict: dict[str,int]) -> list[tuple[str, int]]:
    unsorted_list = []
    for key in char_dict:
        count = char_dict[key]
        unsorted_list.append((key, count))
    sorted_list = sorted(unsorted_list, reverse=True, key=sort_on)
    return sorted_list