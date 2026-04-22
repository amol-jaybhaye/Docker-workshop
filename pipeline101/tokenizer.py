#Goal: Convert User document into Tokens

from pathlib import Path
import sys
import re

# Pre-tokenization (Cleaning)
def pre_tokenize(text):
     # Convert to lowercase
     text = text.lower()
     # Remove punctuation using regex
     text = re.findall(r'\b\w+\b', text)
     return text

# Vocabulary Building
def build_vocabulary(tokens):
     vocab = {"<PAD>": 0, "<UNK>": 1, "<EOS>": 2}  # Special tokens for padding and unknown words
     
     unique_tokens = sorted(list(set(tokens)))
     for idx, token in enumerate(unique_tokens, start=3):  # Start indexing from 3
         vocab[token] = idx + 3
     return vocab

# Tokenization (Encoding)
def encode_tokens(text, vocab):
     tokens = pre_tokenize(text)
     return [vocab.get(token, vocab["<UNK>"]) for token in tokens]

if __name__ == "__main__":
     user_input_path = sys.argv[1]  # Get the document path from command line argument
     if not Path(user_input_path).is_file():
         print(f"Error: File '{user_input_path}' does not exist.")
         sys.exit(1)
     with open(user_input_path, 'r') as file:
         user_document = file.read()
     print(f"User Document: {user_document}")
     tokens = pre_tokenize(user_document)
     vocab = build_vocabulary(tokens)
     encoded_tokens = encode_tokens(user_document, vocab)
     print(f"Encoded Tokens: {encoded_tokens}")