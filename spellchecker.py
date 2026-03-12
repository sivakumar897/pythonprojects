from textblob import TextBlob

# Input sentence
text = input("Enter a sentence: ")

# Create TextBlob object
blob = TextBlob(text)

# Correct spelling
corrected_text = blob.correct()

print("\nOriginal Text:", text)
print("Corrected Text:", corrected_text)