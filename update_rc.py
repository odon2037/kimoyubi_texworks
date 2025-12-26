
import sys

path = 'res/TeXworks.in.rc'
try:
    with open(path, 'r', encoding='latin-1') as f:
        c = f.read()

    c = c.replace('VALUE "FileDescription", "TeXworks"', 'VALUE "FileDescription", "キモ指マンLaTeXエディタ"')
    c = c.replace('VALUE "InternalName", "TeXworks"', 'VALUE "InternalName", "kimoyubi_texworks"')
    c = c.replace('VALUE "OriginalFilename", "TeXworks.exe"', 'VALUE "OriginalFilename", "kimoyubi_texworks.exe"')
    c = c.replace('VALUE "ProductName", "TeXworks"', 'VALUE "ProductName", "キモ指マンLaTeXエディタ"')

    with open(path, 'w', encoding='latin-1') as f:
        f.write(c)
    print("Successfully updated TeXworks.in.rc")
except Exception as e:
    print(f"Error: {e}")
