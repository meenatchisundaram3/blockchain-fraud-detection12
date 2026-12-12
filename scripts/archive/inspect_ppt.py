import pptx
import sys
import os

def dump_ppt(path, out_path):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return
    prs = pptx.Presentation(path)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"================ {path} (Slides: {len(prs.slides)}) ================\n")
        for idx, slide in enumerate(prs.slides):
            texts = []
            shape_info = []
            for s_idx, shape in enumerate(slide.shapes):
                s_name = shape.name
                if shape.has_text_frame:
                    t_lines = [p.text.strip() for p in shape.text_frame.paragraphs if p.text.strip()]
                    if t_lines:
                        texts.append("\n".join(t_lines))
                if shape.has_table:
                    table = shape.table
                    rows = []
                    for row in table.rows:
                        row_cells = [cell.text.strip().replace("\n", " ") for cell in row.cells]
                        rows.append(" | ".join(row_cells))
                    texts.append("[TABLE]\n" + "\n".join(rows))
                if shape.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
                    shape_info.append(f"[PICTURE: {s_name}]")
            f.write(f"\n--- Slide {idx+1} ---\n")
            if shape_info:
                f.write(f"Shapes: {', '.join(shape_info)}\n")
            for t in texts:
                f.write(f"  * {t}\n")

if __name__ == "__main__":
    dump_ppt("hari.pptx", "hari_dump.txt")
    dump_ppt("Review_1_Presentation_Final.pptx", "review1_dump.txt")
    print("Dump completed.")
