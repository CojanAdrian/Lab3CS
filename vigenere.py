# Laboratory Work no. 3 - Polyalphabetic ciphers
# Task 3.2 - Vigenere cipher for messages in Romanian (31 letters, coded 0, 1, ..., 30)
# Encryption: c[i] = (m[i] + k[i]) mod 31
# Decryption: m[i] = (c[i] - k[i]) mod 31

ALPHABET = ["A", "Ă", "Â", "B", "C", "D", "E", "F", "G", "H", "I", "Î", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "Ș", "T", "Ț", "U", "V", "W", "X", "Y", "Z"]
N = len(ALPHABET)


def normalize_letter(ch):
    # S and T with cedilla are the same letters as S and T with comma below
    if ch == "Ş" or ch == "ş":
        return "Ș"
    if ch == "Ţ" or ch == "ţ":
        return "Ț"
    return ch.upper()


def get_code(letter):
    for i in range(N):
        if ALPHABET[i] == letter:
            return i
    return -1


def find_invalid_char(text, allow_spaces):
    for ch in text:
        if ch == " " and allow_spaces:
            continue
        if get_code(normalize_letter(ch)) == -1:
            return ch
    return None


def prepare_text(text):
    # first we remove the spaces, then all letters become uppercase
    no_spaces = text.replace(" ", "")
    result = ""
    for ch in no_spaces:
        result = result + normalize_letter(ch)
    return result


def show_allowed_chars():
    print("Allowed characters: 'A'-'Z', 'a'-'z' and the Romanian letters Ă Â Î Ș Ț / ă â î ș ț.")


def read_text(message):
    while True:
        text = input(message)
        bad = find_invalid_char(text, True)
        if bad is not None:
            print("Invalid character: '" + bad + "'")
            show_allowed_chars()
            print("Spaces are allowed, they will be removed.")
        elif prepare_text(text) == "":
            print("The text is empty! Please enter at least one letter.")
        else:
            return prepare_text(text)


def read_key():
    while True:
        key = input("Enter the key (at least 7 letters): ").strip()
        bad = find_invalid_char(key, False)
        if bad is not None:
            print("Invalid character in key: '" + bad + "'")
            show_allowed_chars()
            print("The key must not contain spaces.")
        elif len(key) < 7:
            print("The key is too short (" + str(len(key)) + " letters). The length of the key must be at least 7.")
        else:
            return prepare_text(key)


def encrypt(message, key):
    result = ""
    for i in range(len(message)):
        m = get_code(message[i])
        k = get_code(key[i % len(key)])
        c = (m + k) % N
        result = result + ALPHABET[c]
    return result


def decrypt(cipher, key):
    result = ""
    for i in range(len(cipher)):
        c = get_code(cipher[i])
        k = get_code(key[i % len(key)])
        m = (c - k) % N
        result = result + ALPHABET[m]
    return result


def print_table(text, key, result, operation):
    # prints the table like in the example from the laboratory work
    full_key = ""
    for i in range(len(text)):
        full_key = full_key + key[i % len(key)]

    if operation == "1":
        names = ["Message M", "Key K", "Code M", "Code K", "M+K mod 31", "Cipher C"]
    else:
        names = ["Cipher C", "Key K", "Code C", "Code K", "C-K mod 31", "Message M"]

    row1 = names[0].ljust(12)
    row2 = names[1].ljust(12)
    row3 = names[2].ljust(12)
    row4 = names[3].ljust(12)
    row5 = names[4].ljust(12)
    row6 = names[5].ljust(12)
    for i in range(len(text)):
        row1 = row1 + text[i].rjust(3)
        row2 = row2 + full_key[i].rjust(3)
        row3 = row3 + str(get_code(text[i])).rjust(3)
        row4 = row4 + str(get_code(full_key[i])).rjust(3)
        row5 = row5 + str(get_code(result[i])).rjust(3)
        row6 = row6 + result[i].rjust(3)
    print(row1)
    print(row2)
    print()
    print(row3)
    print(row4)
    print(row5)
    print(row6)


def print_alphabet():
    line1 = ""
    line2 = ""
    for i in range(N):
        line1 = line1 + ALPHABET[i].rjust(3)
        line2 = line2 + str(i).rjust(3)
    print(line1)
    print(line2)


def main():
    print("Vigenere cipher - Romanian alphabet (n = 31)")
    print_alphabet()
    while True:
        print("\n1 - Encryption")
        print("2 - Decryption")
        print("0 - Exit")
        op = input("Choose the operation: ").strip()
        if op == "0":
            break
        if op != "1" and op != "2":
            print("Invalid option! Please enter 0, 1 or 2.")
            continue

        key = read_key()
        if op == "1":
            text = read_text("Enter the message: ")
            result = encrypt(text, key)
        else:
            text = read_text("Enter the cryptogram: ")
            result = decrypt(text, key)

        print()
        print_table(text, key, result, op)
        print()
        if op == "1":
            print("Cryptogram: C =", result)
        else:
            print("Decrypted message: M =", result)


if __name__ == "__main__":
    main()
