Optical Character Recognition 🖼️ ➡️ 📊
A simple and effective Python script to extract tabular data from JPEG/PNG screenshots and save it into a CSV file. This tool uses OCR (Optical Character Recognition) to read the text and smartly detects table structures.

🛠️ Tech Stack / Libraries Used
Python 3.x
Tesseract OCR: The core engine that reads text from images.
pytesseract: Python wrapper for Tesseract.
img2table: A smart library specifically designed to detect and extract tables from images.
OpenCV (opencv-python-headless): Used internally for image processing (headless version for servers without GUI).
Pandas: To structure the extracted data and save it as a CSV.

🚀 Setup & Installation (For Ubuntu)
Follow these steps carefully to set up the project on your Ubuntu server.

Step 1: Install System Dependencies
Tesseract OCR and a graphics library (required by OpenCV) must be installed on your system. Run these commands:

sudo apt updatesudo apt install tesseract-ocr libgl1 -y
(Note: If you ever need to extract Hindi text, also run: sudo apt install tesseract-ocr-hin)

Step 2: Create a Virtual Environment
It is highly recommended to use a virtual environment so your system Python packages stay clean. Ubuntu's newer versions enforce this.
# Install venv package if not already installed
sudo apt install python3-venv -y

# Create a virtual environment named 'ocr_env'
python3 -m venv ocr_env

# Activate the virtual environment
source ocr_env/bin/activate
(You will know it's activated when you see (ocr_env) at the start of your terminal prompt).

Step 3: Install Python Libraries
With your virtual environment activated, install the required Python packages:
pip install pytesseract img2table opencv-python-headless pandas

💻 How to Use
1. Place your screenshot (e.g., table_screenshot.jpeg) in the same folder as the script.
2. Open the script (scrap_script.py) and update the IMAGE_FILE variable at the bottom with your image file name.
3. Run the script:
   
python3 scrap_script.py

4. If a table is found, it will be printed in the terminal and a CSV file named scraped_table.csv will be automatically generated in the same folder.
