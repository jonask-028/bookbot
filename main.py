from stats import count_words, count_characters, chars_dict_to_sorted_list
import sys

def get_book_text(book_path: str) -> str:
    with open(book_path, 'r') as file:
        file_contents = file.read()
        
    return file_contents

def print_report(book_path: str, word_count: int, sorted_char_counts: list[tuple[str, int]]) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words.")
    print("--------- Character Count -------")
    for char_tuple in sorted_char_counts:
        char = char_tuple[0]
        count = char_tuple[1]
        if char.isalpha():
            print(f"{char}: {count}")
        else:
            continue
    print("============= END ===============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    word_count = count_words(book_text)
    character_count = count_characters(book_text)
    sorted_char_counts = chars_dict_to_sorted_list(character_count)
    print_report(book_path, word_count, sorted_char_counts)

main()