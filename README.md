🔐 Secret Code Language (Python)

A simple Python program that encodes and decodes text using a custom algorithm.
It adds random characters for encoding, then removes and reorders characters to decode.

🚀 Features

Encode any text into a secret format.

Decode back to the original message.

Random characters are added during encoding for obfuscation.

Works for words of length ≥ 3 characters.

Runs in a continuous loop until stopped.

🖥️ How It Works

Encoding (option = 0)

Moves the first letter of the text to the end.

Adds 3 random letters at the beginning and 3 random letters at the end.

Example:

Input:  hello
Encoded: AbChelloDEx


Decoding (option = 1)

Removes the first 3 and last 3 random characters.

Moves the last character back to the front.

Example:

Encoded: AbChelloDEx
Decoded: hello

▶️ Run the Program

Save the script as secret_code.py.

Run in terminal:

python secret_code.py


Enter your text and choose:

0 → Encode

1 → Decode

⚠️ Limitations

Works best for text with 3 or more characters.

Decoding works only if the encoded format is valid (same encoding method).