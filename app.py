import os
from openpyxl import load_workbook
from PIL import Image, ImageDraw, ImageFont
from img2pdf import convert

TEMPLATE_PATH = "template.png" # your certificate template
EXCEL_PATH = "Student_data.xlsx"       # your Excel file
OUTPUT_DIR = "certificates"
PNG_DIR = os.path.join(OUTPUT_DIR, "PNG")
PDF_DIR = os.path.join(OUTPUT_DIR, "PDF")
FONT_PATH = "Playlist Script.otf"      # font file (must be .ttf or .otf)
FONT_SIZE = 100                        # adjust as you like
NAME_COLUMN = 1                        # 1 = column A, 2 = B, etc.
START_ROW = 2                          # first row with data
END_ROW = 5                           # last row to check


def center_text(draw, text, y, font, img_width):
    # compute width/height of text
    bbox = font.getbbox(text)
    text_w = bbox[2] - bbox[0]
    x = (img_width - text_w) // 2
    draw.text((x, y), text, fill=(80, 60, 20, 255), font=font)


def main():
    os.makedirs(PNG_DIR, exist_ok=True)
    os.makedirs(PDF_DIR, exist_ok=True)

    # load template once
    base_img = Image.open(TEMPLATE_PATH).convert("RGBA")
    W, H = base_img.size
    print("Template size:", W, H)  # should be 2000 x 1414

    # load font
    try:
        font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    except Exception as e:
        print("Font error, using default:", e)
        font = ImageFont.load_default()

    # load Excel
    wb = load_workbook(EXCEL_PATH, data_only=True)
    ws = wb.active

    # choose vertical position for name (relative)
    name_y = int(H * 0.41)  # ~43% of height; tweak if needed

    for r in range(START_ROW, END_ROW + 1):
        cell = ws.cell(row=r, column=NAME_COLUMN)
        if cell.value is None:
            break

        name = str(cell.value).strip()
        if not name:
            continue

        # copy template
        img = base_img.copy()
        draw = ImageDraw.Draw(img)

        # draw centered name
        center_text(draw, name, name_y, font, W)

        # save PNG
        safe_name = "".join(c for c in name if c.isalnum() or c in (" ", "-", "_")).strip()
        if not safe_name:
            safe_name = f"row{r}"
        
        png_path = os.path.join(PNG_DIR, f"{safe_name}.png")
        pdf_path = os.path.join(PDF_DIR, f"{safe_name}.pdf")

        img_rgb = img.convert("RGB")
        img_rgb.save(png_path)
        print(f"Row {r}: {name} -> PNG saved")

        # Convert PNG to PDF
        pdf_bytes = convert(png_path)
        with open(pdf_path, "wb") as f:
            f.write(pdf_bytes)
        print(f"        {name} -> PDF saved")

    print("Done. Check 'certificates/PNG' and 'certificates/PDF'")


if __name__ == "__main__":
    main()
