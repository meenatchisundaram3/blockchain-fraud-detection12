import pptx

prs = pptx.Presentation('Review2-format.pptx')
out = []
out.append(f"Total Slides: {len(prs.slides)}")

for i, slide in enumerate(prs.slides):
    out.append(f"\n==================== SLIDE {i+1} ====================")
    for s_idx, shape in enumerate(slide.shapes):
        pos = f"x={shape.left.inches:.2f}, y={shape.top.inches:.2f}, w={shape.width.inches:.2f}, h={shape.height.inches:.2f}"
        if shape.has_text_frame:
            full_txt = " | ".join(p.text.strip() for p in shape.text_frame.paragraphs if p.text.strip())
            out.append(f"  Shape {s_idx} ({shape.name}) [{pos}]: {full_txt[:120]}")
        elif shape.has_table:
            table = shape.table
            out.append(f"  Table {s_idx} ({shape.name}) [{pos}] {len(table.rows)}x{len(table.columns)}:")
            for r_idx, row in enumerate(table.rows):
                cells_txt = [c.text.strip().replace('\n', ' ') for c in row.cells]
                out.append(f"    R{r_idx}: {cells_txt}")
        elif hasattr(shape, "image"):
            out.append(f"  Image {s_idx} ({shape.name}) [{pos}]")
        else:
            out.append(f"  Shape {s_idx} ({shape.name}) [{pos}] Type={shape.shape_type}")

with open('scripts/template_inspection_utf8.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print("Inspection written to scripts/template_inspection_utf8.txt")

