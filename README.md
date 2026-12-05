Intelligent CV Parser
**Computer Vision | OCR | Document Processing**

An OCR-based Computer Vision project designed to detect, recognize, and extract textual information from Curriculum Vitae (CV) documents.
The system uses image processing and Optical Character Recognition (OCR) techniques to identify text regions and locate important CV sections, providing a foundation for automated resume information extraction.

**OVERVIEW**
CV documents often contain complex layouts, multiple columns, different font sizes, and structured sections.
This project explores how Computer Vision and Optical Character Recognition techniques can be used to process CV images and identify meaningful document components.

**Technologies Used**
Python(main programming language)
OpenCV(Image processing and visual annotation)
Tesseract OCR(Optical Character Recognition)
Matplotlib(Image Visualization)

**SETUP&CONFIGURATION**

1. Install Python
   
 Install Python 3.11 or a compatible version.

Verify the installation:

python --version


2. Install Python Dependencies
   
Open a terminal in your project directory and run:

pip install opencv-python pytesseract matplotlib

Alternatively, install all dependencies using:

pip install -r requirements.txt


3. Install Tesseract OCR

Important: Installing pytesseract through pip does not install the Tesseract OCR engine itself.

Tesseract must be installed separately.

For Windows:

Download the Windows installer from the UB Mannheim Tesseract distribution:
https://github.com/UB-Mannheim/tesseract/wiki

Run the installer.

Complete the installation.

Locate the Tesseract executable (tesseract.exe).

The default installation path is usually:

C:\Program Files\Tesseract-OCR\tesseract.exe

Configure the executable path in your Python script:

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

If Tesseract is installed in a different directory, update the path accordingly.
4. Configure the Input Image

Place your CV image inside the project directory.

Example project structure:

Intelligent-CV-Parser/
│
├── main.py
├── image.jpg
├── requirements.txt
└── README.md

Set the image path in your Python script:

image_path = "image.jpg"
image = cv2.imread(image_path)

IMPORTANT: If your image is stored in another directory, provide its full path.

FOR EXAMPLE IN MY PROGRAMM I HAD IT WORKING WITH THE IMAGE IN MY DESKTOP image_path = r"C:\Users\Admin\Desktop\image.jpg"

**RUN THE PROJECT**

5. Run the Project

Navigate to the project directory and execute:

python main.py

The program will:

Load the input CV image.

Perform OCR text recognition.

Retrieve text coordinates and confidence scores.

Group recognized words into lines.

Identify predefined CV section headings.

Highlight detected headings.

Display the annotated image.

Save the processed image as detected_text.jpg.

**TECHNICAL APPROACH**
1.Image Acquisition – Loading CV images using OpenCV.

2.Image Preprocessing – Applying image transformations to improve OCR readability.

3.Text Recognition – Extracting textual content using Tesseract OCR.

4.Text Localization – Retrieving word-level coordinates and confidence scores.

5.Line Grouping – Organizing recognized words using OCR layout information.

6.Section Detection – Identifying predefined CV headings through text matching.

7.Visual Annotation – Highlighting detected sections on the original document.

**SUPPORTED CV HEADINGS** 
Work Experience

Technical Skills

Education

Languages

Soft Skills

Bachelor's Thesis



