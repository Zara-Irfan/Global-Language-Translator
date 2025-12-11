from googletrans import Translator, LANGUAGES
from difflib import get_close_matches

# Initialize translator
translator = Translator()

# Ask user for text
text_to_translate = input("Enter the text you want to translate: ")

# Show all languages (optional, you can comment this out if too long)
# print("\nAvailable languages:")
# for code, name in LANGUAGES.items():
#     print(f"{name.title()} ({code})")

# Ask user for target language
target_language_input = input("\nEnter the target language (name or code): ").strip().lower()

# Convert language name to code if necessary
if target_language_input in LANGUAGES:
    target_code = target_language_input
else:
    # Try to find closest match
    names = [name.lower() for name in LANGUAGES.values()]
    match = get_close_matches(target_language_input, names, n=1, cutoff=0.6)
    if match:
        # Find the code for matched name
        target_code = [code for code, name in LANGUAGES.items() if name.lower() == match[0]][0]
        print(f"Did you mean '{match[0].title()}'? Using {match[0].title()}.")
    else:
        print("Language not found. Defaulting to English.")
        target_code = "en"

# Translate
translated_text_obj = translator.translate(text_to_translate, dest=target_code)

# Show results
print(f"\nOriginal text: {text_to_translate}")
print(f"Translated text ({LANGUAGES[target_code].title()}): {translated_text_obj.text}")
