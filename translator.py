from deep_translator import GoogleTranslator

print("Language Translation Tool! Type 'exit' to quit.")
while True:
    text = input("\nEnter text to translate: ")
    if text.lower() == 'exit':
        break
    
    target_lang = input("Enter target language code (e.g., 'es' for Spanish, 'fr' for French, 'ur' for Urdu): ")
    
    try:
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
        print(f"Translated: {translated}")
    except Exception as e:
        print("An error occurred:", e)