# IMPORT NECESSARY LIBRARIES 
import cv2
import pytesseract
import matplotlib.pyplot as plt
from pytesseract import Output

# TESSERACT OCR EXECUTABLE
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# LOAD IMAGE (UR OWN IMAGE PATH)

image_path = r"C:\Users\Admin\Desktop\image.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError("Unable to load image")

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# PREPROCESSING 
USE_PREPROCESSING = False

if USE_PREPROCESSING:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, ocr_image = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )
else:
    ocr_image = image_rgb

# OCR TEXT EXTRACTION
extracted_text = pytesseract.image_to_string(
    ocr_image,
    lang="eng"
)

print("Extracted Text:")
print(extracted_text.strip())

# OCR word and position extraction
data = pytesseract.image_to_data(
    ocr_image,
    lang="eng",
    output_type=Output.DICT
)

# HIGHLIGHT IMPORTANT CV SECTION HEADINGS
HEADINGS = [
    "work experience",
    "technical skills",
    "education",
    "languages",
    "soft skills",
    "bachelor's thesis"
]

annotated_image = image.copy()

# GROUP OCR WORDS BY TEXT LINE

lines = {}

for i, word in enumerate(data["text"]):

    word = word.strip()

    if not word:
        continue

    confidence = float(data["conf"][i])

    if confidence < 30:
        continue

    key = (
        data["block_num"][i],
        data["par_num"][i],
        data["line_num"][i]
    )

    if key not in lines:
        lines[key] = {
            "text": [],
            "left": [],
            "top": [],
            "right": [],
            "bottom": []
        }

    x = data["left"][i]
    y = data["top"][i]
    w = data["width"][i]
    h = data["height"][i]

    lines[key]["text"].append(word)
    lines[key]["left"].append(x)
    lines[key]["top"].append(y)
    lines[key]["right"].append(x + w)
    lines[key]["bottom"].append(y + h)

# Detect important headings only
for line in lines.values():

    line_text = " ".join(line["text"]).lower()

    for heading in HEADINGS:

        if heading in line_text:

            x1 = min(line["left"])
            y1 = min(line["top"])
            x2 = max(line["right"])
            y2 = max(line["bottom"])

            cv2.rectangle(
                annotated_image,
                (x1 - 5, y1 - 5),
                (x2 + 5, y2 + 5),
                (255, 0, 0),
                2
            )

# DISPLAY THE RESULT
annotated_rgb = cv2.cvtColor(
    annotated_image,
    cv2.COLOR_BGR2RGB
)

plt.figure(figsize=(12, 7))
plt.imshow(annotated_rgb)
plt.title("CV Section Detection")
plt.axis("off")
plt.tight_layout()
plt.show()

# SAVE THE RESULT
output_path = "detected_text.jpg"

if cv2.imwrite(output_path, annotated_image):
    print(f"Processed image saved as {output_path}")
else:
    print("Error saving image")
