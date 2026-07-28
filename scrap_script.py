import pandas as pd
from img2table.document import Image
from img2table.ocr import TesseractOCR

def extract_table_from_image(image_path, output_csv="extracted_data.csv"):
    print(f"Processing image: {image_path}...")
    
    try:
        # 1. Tesseract OCR initialize karo
        # Lang="eng" for English. Agar data Hindi me hai toh "hin" use karo
        ocr = TesseractOCR(n_threads=1, lang="eng")
        
        # 2. Image load karo
        img = Image(src=image_path)
        
        # 3. Tables extract karo
        # extract_tables() ek list return karta hai jisme table objects hote hain
        tables = img.extract_tables(ocr=ocr, borderless_tables=True)
        
        if not tables:
            print("No tables found in the image!")
            return
        
        print(f"Found {len(tables)} table(s) in the image.")
        
        # 4. Har ek table ko process karo
        all_dfs = []
        for i, table in enumerate(tables):
            # table.df pandas DataFrame me convert ho jata hai
            df = table.df
            
            # Empty rows/columns hata do (optional)
            df.dropna(how="all", inplace=True)
            
            print(f"\n--- Table {i+1} ---")
            print(df.to_string(index=False)) # Terminal me print karega
            
            all_dfs.append(df)
            
        # 5. Sab tables ko ek CSV file me save karo
        if all_dfs:
            # Agar ek se zyada tables hain, toh unhe vertically stack kar diya
            final_df = pd.concat(all_dfs, ignore_index=True)
            final_df.to_csv(output_csv, index=False)
            print(f"\nSuccess! Data saved to {output_csv}")
            
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    # Apne image ka correct path yahan do
    IMAGE_FILE = "/home/ubuntu/sampleTimeSheetSS.jpeg"
    OUTPUT_FILE = "scraped_table.csv"
    
    extract_table_from_image(IMAGE_FILE, OUTPUT_FILE)
