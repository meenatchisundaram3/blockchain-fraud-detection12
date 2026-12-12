import pptx

def verify_ppt(path, out_file="presentation_verification.txt"):
    prs = pptx.Presentation(path)
    with open(out_file, "w", encoding="utf-8") as out:
        out.write(f"==================== {path} ({len(prs.slides)} Slides) ====================\n")
        for idx, slide in enumerate(prs.slides):
            out.write(f"\n--- Slide {idx+1} ---\n")
            for shape in slide.shapes:
                if shape.has_text_frame:
                    txt_lines = [p.text.strip() for p in shape.text_frame.paragraphs if p.text.strip()]
                    if txt_lines:
                        out.write(f"  [{shape.name}]:\n")
                        for line in txt_lines[:5]:
                            out.write(f"     - {line}\n")
                        if len(txt_lines) > 5:
                            out.write(f"     ... ({len(txt_lines)-5} more lines)\n")
                elif shape.has_table:
                    t = shape.table
                    out.write(f"  [TABLE {shape.name} ({len(t.rows)}x{len(t.columns)})]:\n")
                    for r_idx in range(len(t.rows)):
                        row_txt = [c.text.strip().replace('\n', ' ') for c in t.rows[r_idx].cells]
                        out.write(f"     Row {r_idx}: {' | '.join(row_txt)}\n")
                elif shape.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
                    out.write(f"  [PICTURE {shape.name}] (w={shape.width.inches:.2f}\", h={shape.height.inches:.2f}\")\n")

    print(f"Verification output saved to {out_file}")

if __name__ == "__main__":
    verify_ppt("AEGIS_AI_Review_1_Presentation.pptx")
