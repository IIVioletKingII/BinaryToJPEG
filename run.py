"""
This script removes any leading garbage data from a JPEG file
and saves the cleaned image to a new file.

Enter the filename of the corrupted JPEG file below.
"""

filename = '675882dfdacf8ed147f2394d-e27b319346be4b9f8a6a3ffc82d6b321'

with open(filename, 'rb') as f:
    data = f.read()

# Find where the JPEG starts
jpeg_headers = [
    b'\xFF\xD8\xFF\xE0',  # JFIF
    b'\xFF\xD8\xFF\xE1',  # Exif
    b'\xFF\xD8\xFF\xEE',  # Adobe
    b'\xFF\xD8\xFF\xDB',  # Quantization Table (rare but valid)
    b'\xFF\xD8'           # Generic fallback
]

# Find first matching JPEG header
jpeg_start = -1
for header in jpeg_headers:
    jpeg_start = data.find(header)
    if jpeg_start != -1:
        break

# Handle error
if jpeg_start == -1:
    raise ValueError('No valid JPEG header found.')

# Slice from JPEG start to end
garbage = data[:jpeg_start]
cleaned = data[jpeg_start:]

out_file = f'{filename}_fixed.jpg'

# Write to new file
with open(out_file, 'wb') as f:
    f.write(cleaned)

print(f'Garbage (hex): {garbage.hex()}')
print(f'Saved as {out_file}')
