import pptx
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.dml.color import RGBColor

prs = pptx.Presentation("hari.pptx")

with open("hari_deep_dump.txt", "w", encoding="utf-8") as out:
    for idx, slide in enumerate(prs.slides):
        out.write(f"\n=================== SLIDE {idx+1} ===================\n")
        out.write(f"Background: {slide.background}\n")
        for s_idx, shape in enumerate(slide.shapes):
            out.write(f"Shape {s_idx}: name='{shape.name}', type={shape.shape_type}, left={shape.left.inches:.2f}, top={shape.top.inches:.2f}, w={shape.width.inches:.2f}, h={shape.height.inches:.2f}\n")
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    if p.text.strip():
                        font_color = None
                        if p.runs and p.runs[0].font.color and p.runs[0].font.color.type == 1:
                            font_color = str(p.runs[0].font.color.rgb)
                        f_name = p.runs[0].font.name if p.runs else None
                        f_size = p.runs[0].font.size.pt if p.runs and p.runs[0].font.size else None
                        f_bold = p.runs[0].font.bold if p.runs else None
                        out.write(f"   [P] align={p.alignment} text='{p.text}' | font={f_name} size={f_size} bold={f_bold} color={font_color}\n")
            if shape.has_table:
                t = shape.table
                out.write(f"   [TABLE] {len(t.rows)}x{len(t.columns)}\n")
                for r_idx, row in enumerate(t.rows):
                    for c_idx, cell in enumerate(row.cells):
                        cell_fill = cell.fill.fore_color.rgb if cell.fill and cell.fill.type == 1 else None
                        p = cell.text_frame.paragraphs[0] if cell.text_frame.paragraphs else None
                        f_name = p.runs[0].font.name if p and p.runs else None
                        f_size = p.runs[0].font.size.pt if p and p.runs and p.runs[0].font.size else None
                        f_bold = p.runs[0].font.bold if p and p.runs else None
                        out.write(f"      Cell ({r_idx},{c_idx}): fill={cell_fill} text='{cell.text}' font={f_name} {f_size}pt bold={f_bold}\n")

print("Deep dump completed.")
