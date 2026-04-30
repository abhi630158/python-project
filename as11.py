

import os
 
# ============================================================
# 1. Read a Text File
# ============================================================
def read_text_file(filepath):
    print("=== 1. Read Text File ===")
    with open(filepath, 'r') as f:
        print(f.read())
 
 
# ============================================================
# 2. Write Text to .txt File using FileIO (binary stream / InputStream equivalent)
# ============================================================
def write_text_using_stream(filepath, content):
    print("\n=== 2. Write Text using Stream (FileIO) ===")
    with open(filepath, 'wb') as f:          # 'wb' = binary write (InputStream equivalent)
        f.write(content.encode('utf-8'))
    print(f"Content written to '{filepath}' successfully.")
 
 
# ============================================================
# 3. Read a File Stream (byte by byte using FileIO)
# ============================================================
def read_file_stream(filepath):
    print("\n=== 3. Read File Stream ===")
    with open(filepath, 'rb') as f:          # 'rb' = binary read stream
        while chunk := f.read(1):            # read 1 byte at a time
            print(chunk.decode('utf-8'), end='')
    print()
 
 
# ============================================================
# 4. Read a File Stream that Supports Random Access
# ============================================================
def read_file_random_access(filepath):
    print("\n=== 4. Read File with Random Access ===")
    with open(filepath, 'rb') as f:          # FileIO supports random access via seek/tell
        print(f"File size : {os.path.getsize(filepath)} bytes")
        print(f"Current position: {f.tell()}")
        content = f.read()
        print(f"Content:\n{content.decode('utf-8')}")
        print(f"End position: {f.tell()}")
 
 
# ============================================================
# 5. Read File Adjusted to a Particular Index using seek()
# ============================================================
def read_file_with_seek(filepath, index):
    print(f"\n=== 5. Read File Using seek() from index {index} ===")
    with open(filepath, 'rb') as f:
        f.seek(index)                        # move pointer to given index
        print(f"Reading from byte index {index}:")
        print(f.read().decode('utf-8'))
 
 
# ============================================================
# 6. Check File Read and Write Access Permissions
# ============================================================
def check_file_permissions(filepath):
    print("\n=== 6. Check File Read/Write Permissions ===")
    if os.path.exists(filepath):
        print(f"File     : {filepath}")
        print(f"Can Read : {os.access(filepath, os.R_OK)}")
        print(f"Can Write: {os.access(filepath, os.W_OK)}")
        print(f"Can Execute: {os.access(filepath, os.X_OK)}")
    else:
        print("File does not exist.")
 
 
# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    FILE = "sample.txt"
 
    # Create sample file for demo
    with open(FILE, 'w') as f:
        f.write("Hello, World!\nPython File IO Demo.\nThird line here.")
 
    read_text_file(FILE)
    write_text_using_stream("output.txt", "Hello from OutputStream!\nSecond line.")
    read_file_stream(FILE)
    read_file_random_access(FILE)
    read_file_with_seek(FILE, 7)
    check_file_permissions(FILE)