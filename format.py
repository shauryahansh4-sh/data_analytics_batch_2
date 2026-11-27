
alphabets = "abcdefghijklmnopqrstuvwxyz"

vowels = "aeiou"


for ch in alphabets:
    if ch in vowels:
        vowel_count = vowel_count + 1

# Step 4: Find consonants
consonant_count = 0

for ch in alphabets:
    if ch not in vowels:
        consonant_count = consonant_count + 1

# Step 5: Display output using f-string
print(f"Total vowels = {vowel_count}")
print(f"Total consonants = {consonant_count}")