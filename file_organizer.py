import os
import shutil
import hashlib
folder = input("Enter folder path: ")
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
            try:
             shutil.move(path,folder)
            except FileNotFoundError:
                print(f"{a[0]} this file not found")
    with open(notes_path,"w") as f:
        pass
dict1 = {}
for i in os.listdir(folder):
    p = os.path.join(folder,i)
    if os.path.isfile(p):
     with open(p,"rb") as f:
        data = f.read()
     h = hashlib.md5(data).hexdigest()
     if h in dict1.values():
            func("duplicate",i)
     dict1[i]=h
for i in os.listdir(folder):
    ext = os.path.splitext(i)
    a = ext[-1]
    if i == "log.txt":
        continue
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
undo()














