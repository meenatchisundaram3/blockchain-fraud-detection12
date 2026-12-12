import pptx
from pptx.enum.shapes import MSO_SHAPE_TYPE

def analyze_ppt(path, out_path):
    prs = pptx.Presentation(path)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"Presentation: {path}\n")
        f.write(f"Slide dimensions: {prs.slide_width.inches:.2f} x {prs.slide_height.inches:.2f} inches\n")
        f.write(f"Number of slides: {len(prs.slides)}\n\n")

        for idx, slide in enumerate(prs.slides):
            f.write(f"================ SLIDE {idx+1} ================\n")
            f.write(f"Layout Name: {slide.slide_layout.name}\n")
            for s_idx, shape in enumerate(slide.shapes):
                shape_type = shape.shape_type
                pos = f"Left: {shape.left.inches:.2f}, Top: {shape.top.inches:.2f}, W: {shape.width.inches:.2f}, H: {shape.height.inches:.2f}"
                if shape.has_text_frame:
                    tf = shape.text_frame
                    lines = [p.text for p in tf.paragraphs if p.text.strip()]
                    full_text = " | ".join(lines)
                    p_fonts = []
                    for p in tf.paragraphs:
                        r_fonts = [f"{r.font.name} {r.font.size.pt if r.font.size else 'None'}pt (bold={r.font.bold})" for r in p.runs if r.text.strip()]
                        p_fonts.append(f"P(runs={r_fonts})")
                    f.write(f"  Shape {s_idx} [TEXT] '{shape.name}' ({pos}): \"{full_text}\"\n")
                    f.write(f"     Fonts: {p_fonts}\n")
                elif shape.has_table:
                    table = shape.table
                    f.write(f"  Shape {s_idx} [TABLE] '{shape.name}' ({pos}): {len(table.rows)} rows x {len(table.columns)} cols\n")
                    for r_i, row in enumerate(table.rows):
                        r_txts = [cell.text.replace("\n", " ").strip() for cell in row.cells]
                        f.write(f"     Row {r_i}: {' | '.join(r_txts)}\n")
                elif shape_type == MSO_SHAPE_TYPE.PICTURE:
                    f.write(f"  Shape {s_idx} [PICTURE] '{shape.name}' ({pos})\n")
                else:
                    f.write(f"  Shape {s_idx} [{shape_type}] '{shape.name}' ({pos})\n")

if __name__ == "__main__":
    analyze_ppt("hari.pptx", "hari_style_dump.txt")
    analyze_ppt("Review_1_Presentation_Final.pptx", "review1_style_dump.txt")
    print("Style analysis finished.")
