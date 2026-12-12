import os
import sys
import time

def convert_pptx_to_pdf_and_images():
    import win32com.client
    
    pptx_path = os.path.abspath(r"d:\finalyear project\Review_1_Presentation_Final.pptx")
    pdf_path = os.path.abspath(r"d:\finalyear project\sundar_review_1.pdf")
    pdf_temp = os.path.abspath(r"d:\finalyear project\sundar_review_1_clean.pdf")
    preview_dir = os.path.abspath(r"d:\finalyear project\sundar_previews")
    os.makedirs(preview_dir, exist_ok=True)

    print("Starting PowerPoint application via COM...")
    powerpoint = win32com.client.Dispatch("PowerPoint.Application")
    # Do not set Visible = 0 because sometimes it causes COM errors, or try/except
    try:
        deck = powerpoint.Presentations.Open(pptx_path, WithWindow=False)
        print("Presentation opened. Exporting PDF...")
        
        # Save to temp PDF first to avoid locked file error
        try:
            deck.SaveAs(pdf_path, 32) # 32 = ppSaveAsPDF
            print(f"Directly saved to: {pdf_path}")
        except Exception as e:
            print(f"Direct save failed ({e}), saving to temp: {pdf_temp}")
            deck.SaveAs(pdf_temp, 32)
            try:
                if os.path.exists(pdf_path):
                    os.remove(pdf_path)
                os.rename(pdf_temp, pdf_path)
                print(f"Renamed temp to: {pdf_path}")
            except Exception as e2:
                print(f"Could not replace locked pdf ({e2}). Saved as {pdf_temp}")

        print("Exporting slide images to sundar_previews...")
        for i, slide in enumerate(deck.Slides, start=1):
            out_img = os.path.join(preview_dir, f"page_{i}.png")
            slide.Export(out_img, "PNG", 1920, 1080)
        print("Exported all 20 slide previews successfully.")
        
        deck.Close()
    finally:
        try:
            powerpoint.Quit()
        except:
            pass

if __name__ == "__main__":
    convert_pptx_to_pdf_and_images()
