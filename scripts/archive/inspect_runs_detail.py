import pptx

prs = pptx.Presentation("hari.pptx")
with open("hari_runs_detail.txt", "w", encoding="utf-8") as out:
    for idx, slide in enumerate(prs.slides):
        out.write(f"\n==================== SLIDE {idx+1} ====================\n")
        for s_idx, shape in enumerate(slide.shapes):
            out.write(f"\n--- Shape {s_idx} ({shape.name}, type={shape.shape_type}) ---\n")
            if shape.has_text_frame:
                tf = shape.text_frame
                for p_idx, p in enumerate(tf.paragraphs):
                    runs_desc = []
                    for r in p.runs:
                        font_color = str(r.font.color.rgb) if r.font.color and r.font.color.type == 1 else "None"
                        runs_desc.append(f"['{r.text}', font={r.font.name}, size={r.font.size.pt if r.font.size else None}, bold={r.font.bold}, color={font_color}]")
                    out.write(f"  P{p_idx} (align={p.alignment}): {' + '.join(runs_desc)}\n")
            if shape.has_table:
                t = shape.table
                for r_idx, row in enumerate(t.rows):
                    for c_idx, cell in enumerate(row.cells):
                        cell_runs = []
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                font_color = str(r.font.color.rgb) if r.font.color and r.font.color.type == 1 else "None"
                                cell_runs.append(f"['{r.text}', font={r.font.name}, size={r.font.size.pt if r.font.size else None}, bold={r.font.bold}, color={font_color}]")
                        out.write(f"  Table Cell ({r_idx},{c_idx}): {' + '.join(cell_runs)}\n")

print("Runs detail dump finished.")
