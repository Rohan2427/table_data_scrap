import pandas as pd
from img2table.document import Image
from img2table.ocr import TesseractOCR

def extract_table_from_image(image_path, output_csv="extracted_data.csv"):
    print(f"Processing image: {image_path}...")
    
    try:
        # 1. Tesseract OCR initialize
        ocr = TesseractOCR(n_threads=1, lang="eng")
        
        # 2. Load Image
        img = Image(src=image_path)
        
        # 3. Extract Table
        tables = img.extract_tables(ocr=ocr, borderless_tables=True)
        
        if not tables:
            print("No tables found in the image!")
            return
        
        print(f"Found {len(tables)} table(s) in the image.")
        
        # 4. process the table
        all_dfs = []
        for i, table in enumerate(tables):
            # DataFrame convert
            df = table.df
            
            # remove empty cells (optional)
            df.dropna(how="all", inplace=True)
            
            print(f"\n--- Table {i+1} ---")
            print(df.to_string(index=False)) # Terminal me print karega
            
            all_dfs.append(df)
            
        # 5. CSV file save
        if all_dfs:
            # vertically stacking table
            final_df = pd.concat(all_dfs, ignore_index=True)
            final_df.to_csv(output_csv, index=False)
            print(f"\nSuccess! Data saved to {output_csv}")
            
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    # image path
    IMAGE_FILE = "/home/ubuntu/sampleTimeSheetSS.jpeg"
    OUTPUT_FILE = "scraped_table.csv"
    
    extract_table_from_image(IMAGE_FILE, OUTPUT_FILE)
