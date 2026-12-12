import pptx
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.dml.color import RGBColor

prs = pptx.Presentation("hari.pptx")

for idx, slide in enumerate(prs.slides):
    print(f"\n=================== SLIDE {idx+1} ===================")
    for s_idx, shape in enumerate(slide.shapes):
        fill_info = "None"
        if hasattr(shape, "fill"):
            if shape.fill.type == 1: # solid
                fill_info = f"Solid({shape.fill.fore_color.rgb})"
        line_info = "None"
        if hasattr(shape, "line"):
            if shape.line.color and shape.line.color.type == 1:
                line_info = f"Color({shape.line.color.rgb}), W={shape.line.width.pt if shape.line.width else 'def'}"
        
        print(f"Shape {s_idx}: '{shape.name}', type={shape.shape_type}, left={shape.left.inches:.2f}, top={shape.top.inches:.2f}, w={shape.width.inches:.2f}, h={shape.height.inches:.2f}, fill={fill_info}, line={line_info}")
