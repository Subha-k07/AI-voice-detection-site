import base64

# Replace 'sample.mp3' with your actual file path
file_path = 'sample.mp3'

with open(file_path, "rb") as audio_file:
    # Read the binary data and encode it to base64
    encoded_string = base64.b64encode(audio_file.read())
    
    # Decode to utf-8 to get a string format
    base64_audio = encoded_string.decode('utf-8')

# Print the first 100 characters to verify
print(base64_audio[:100])