# Laboratory Work no. 3 - Polyalphabetic ciphers

Task 3.2 (my number in the group list is 8, even number) - the Vigenère cipher for
messages in Romanian (31 letters, coded 0, 1, ..., 30).

- the key must have at least 7 letters
- only the letters A-Z, a-z and Ă Â Î Ș Ț are accepted, for other characters the program shows the allowed range
- spaces are removed from the message, then all letters become uppercase

Formulas:
- encryption: `c[i] = (m[i] + k[i]) mod 31`
- decryption: `m[i] = (c[i] - k[i]) mod 31`

The program also prints the table with the codes of the message, of the key and of the result.

## How to run

```
python vigenere.py
```
