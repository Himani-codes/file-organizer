# File Organizer

## What it does
A Python script that organizes the files in a folder into subfolders by file type: Images, Music, Documents and pdfs and detects duplicate files, log file and restore files to their original location.

## Features
- Uses a function to avoid repeating the code that creates the folder and moves the file.
- Uses match-case to choose the folder name from the file extension.
- Creates each subfolder only if it does not exist yet, so the script can run again without errors.
- Skips file types it does not know and leaves existing folders alone.
- It uses duplicate folder for those files with identical content.
- It uses log.txt file to show which file moved in which folder.
- Provides an undo function to restores files to their original location.
- Required Python 3.10 or later and no external libraries required

## How to run
```
python file_organizer.py
```

## Concepts used
- os and shutil modules
- Hashlib module
- Functions and parameters
- match-case
- File extensions with os.path.splitext
- undo function and log file
