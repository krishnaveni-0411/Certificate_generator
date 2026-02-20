# Certificate Generator (PNG + PDF)

This script generates personalized certificates from a template image and an Excel sheet.  
For each row in the Excel file, it writes the name onto the template using the font, saves a PNG, and then converts it to a PDF.

## Files

- `app.py` – main script
- `template.png` – certificate template
- `data.xlsx` – Excel file with names (column A by default)
- `Playlist Script.otf` – font file (any `.otf/.ttf` works)
- `certificates/PNG/` – generated PNG certificates
- `certificates/PDF/` – generated PDF certificates


## Requirements

Install Python packages:

```bash
pip install pillow openpyxl img2pdf
```

## Usage
Excel format
data.xlsx should have names in a single column:

By default, the script reads:
NAME_COLUMN = 1 → column A
START_ROW = 1
END_ROW = 7

Adjust these in app.py if your data starts later or is in another column.

## How it works
Configuration (inside app.py)
Key settings you can change:

TEMPLATE_PATH = "template.png"       # template image
EXCEL_PATH = "data.xlsx"             # Excel file
FONT_PATH = "Playlist Script.otf"    # font file
FONT_SIZE = 100                      # font size
NAME_COLUMN = 1                      # Excel column index (1=A)
START_ROW = 1                        # first data row
END_ROW = 7                          # last data row

Vertical position of the name:
name_y = int(H * 0.41)               # 41% of image height
Increase or decrease 0.41 to move the name down or up on the certificate.

# How to run
Place these files in the same folder:

app.py
template.png
data.xlsx
Playlist Script.otf
Open a terminal in that folder and run:

# After it finishes, check:
certificates/PNG/ for PNG certificates
certificates/PDF/ for PDF certificates

# Changing the font
To use a different font:
Put the .ttf or .otf file next to app.py.
Update:
FONT_PATH = "YourFontName.ttf"


# Notes
If the script prints Font error, using default, the font file name or path is wrong; check FONT_PATH.

If names appear too high or low, adjust name_y (for example 0.38, 0.45, etc.) and rerun.
