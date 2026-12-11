# Smart Folder Organizer & Duplicate File Reporter

A beginner-friendly Python command-line project that:
- Sorts files into folders such as Documents, Images, Data, Code, Audio, Videos and Others.
- Detects duplicate file content using SHA-256 checksums.
- Avoids overwriting files with the same name.
- Uses a preview-first approach. It never deletes duplicate files.

## Requirements
- Python 3.8 or later
- No external packages

## Run

Preview the organization plan first:

```bash
python organizer.py "sample_files"
```

Actually move the files only after checking the preview:

```bash
python organizer.py "sample_files" --apply
```

Replace `sample_files` with the path to a folder you created for testing.

## Safety
Test with copies of sample files, not important personal folders. The default mode does not change files. Duplicate files are reported but never deleted.

## Python concepts used
`pathlib`, loops, dictionaries, functions, command-line arguments, file handling, SHA-256 hashing, exception handling and `shutil`.
