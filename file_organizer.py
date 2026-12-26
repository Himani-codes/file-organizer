import os
import shutil
import hashlib
folder = input("Enter path : ")
try:
 if not os.path.isdir(folder):
    raise FileNotFoundError
except FileNotFoundError:
    print("no such folder exist")
    exit()
def func(b,i):
    path = os.path.join(folder,b)
    os.makedirs(path,exist_ok=True)
    src = os.path.join(folder,i)
    shutil.move(src,path)
    notes_path = os.path.join(folder,"log.txt")
    with open(notes_path,"a") as f:
        f.write(f"{i} --> {b}\n")
def undo():
    notes_path = os.path.join(folder,"log.txt")
    with open(notes_path,"r") as f:
         for i in f:
            a = i.strip().split(" --> ")
            path = os.path.join(folder,a[1],a[0])
            o = os.path.join(folder,a[0])
            if os.path.exists(o):
                print(f"{a[0]} already exist")
            else:
                try:
                 shutil.move(path,folder)
                except FileNotFoundError:
                    print(f"{a[0]}this file is not found")
    with open(notes_path,"w") as f:
        pass
hashes = set()
for i in os.listdir(folder):
    p = os.path.join(folder,i)
    if os.path.isfile(p):
     with open(p,"rb") as f:
        data = f.read()
     h = hashlib.sha256(data).hexdigest()
     if h in hashes:
            func("duplicate",i)
     else:
        hashes.add(h)
for i in os.listdir(folder):
    ext = os.path.splitext(i)
    a = ext[-1].lower()
    if i == "log.txt":
        continue
    p = os.path.join(folder,i)
    if os.path.isfile(p):
     match a:
        case ".jpg" | ".png":
             b = "Images"
             func(b,i)
        case ".mp3":
            b = "Music"
            func(b,i)
        case ".docx" | ".txt":
            b = "Documents"
            func(b,i)
        case ".pdf":
            b = "pdfs"
            func(b,i)
name = input("do you want to go back : write yes or no: ")
if name.lower()== "yes":
    undo()
