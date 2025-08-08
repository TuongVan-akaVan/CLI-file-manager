
# Overall

### file-manager-CLI

A Python CLI tool for bulk file operations:
  - cleaning filenames
  - mass relabeling files with project and datatype
  - organizing files into folders by project and datatype
  - CSV/Excel/JSON/TXT conversion
  - merging datasets with schema checks
  - deduping files and folders.

## Features
- **Bulk rename** files by project and datatype
- **Clean filenames** by removing spaces, special characters, and normalizing text to camelCase format.
- **Organize files** into folders by project and datatype, moving and renaming folders as needed.
- **Format conversion** between CSV, Excel, JSON, and TXT.
- **Merge datasets** into a single file with optional schema validation.
- **Deduplicate** files and folders.

## Installation
  step 1: Clone or download the repository to your local machine.
  
  step 2: Navigate to the project root directory.
  
  step 3: Run the `main.py` script to start the tool.
  
  step 4: Use the `<help>` command within the tool to view detailed instructions for each command.


## Usage

Run from the terminal after installation:

```bash
python main.py
<command> [options]
```
> **⚠️ Note:**
> Run the CLI tool from the parent directory or any directory above the target file or folder for it to work correctly.
> Strictly follow the instructions from <help> command to get the operations done correctly, other mischievous attempts might result in unexpected behaviour

**Examples:**

```bash
# Bulk rename files
python main.py
clean-name .Desktop/test-data
```

## Requirements

* Python 3+
* See `requirements.txt` for dependencies.

# Future Development
## Technical Features
- Auto clean data files for Data Analysis project
- Allow file preview before changes and after changes
- Extract metadata from files
- File versioning system
## General User Experience
- Auto complete short hand command
- Better error handling for wrong syntax from users
- More human-friendly CLI interface


