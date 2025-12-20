import sys
import os
import cv2
import analyzerif
import hinatazaka46 as hinata
from constants import ARTIST_PHOTO_PATH

def main():
    if len(sys.argv) != 2:
        print("Usage: python bot-header.py <photo_path1>")
        sys.exit(1)

    analyzer = analyzerif.AnalyzerIF()
    analyzer.init_db(ARTIST_PHOTO_PATH) # type: ignore

    photo_path = sys.argv[1]

    create_header_photo(photo_path, analyzer)

def create_header_photo(photo_path: str, analyzer: analyzerif.AnalyzerIF) -> None:
    faces = analyzer.locate_members(photo_path)

    # Print detected member names (English) for quick CLI feedback
    print([hinata.id_to_name(id, en=True) for id in sorted([id for id, _ in faces])])

    if not faces:
        print("No known members detected.")
        return

    image = cv2.imread(photo_path)
    if image is None:
        print(f"Failed to read image: {photo_path}")
        return

    # Fixed colors
    box_color_bgr = (0, 255, 0)  # #00FF00
    text_color_rgb = (0, 0, 0)   # #000000

    font = cv2.FONT_HERSHEY_TRIPLEX
    base_font_scale = 0.7
    min_scale = 0.4
    max_scale = 2.0
    thickness = 1
    pad = 6
    for id, face in faces:
        try:
            bbox = face.bbox.astype(int)
            x1, y1, x2, y2 = bbox
        except Exception:
            continue

        # Draw bounding boxes (fixed green)
        cv2.rectangle(image, (x1, y1), (x2, y2), box_color_bgr, 2)

        label = hinata.id_to_name(id, en=True)

        # Scale font relative to face height
        bbox_h = max(1, y2 - y1)
        target_text_h = max(12, int(bbox_h * 0.25))  # aim for ~25% of face height
        (ref_w, ref_h), _ = cv2.getTextSize(label, font, 1.0, 1)
        if ref_h <= 0:
            desired_scale = base_font_scale
        else:
            desired_scale = target_text_h / ref_h
            desired_scale = min(max(desired_scale, min_scale), max_scale)

        (text_w, text_h), baseline = cv2.getTextSize(label, font, desired_scale, thickness)
        pad_local = max(pad, int(bbox_h * 0.05))

        # Prefer placing label above box; if not enough space, place below
        h_img, w_img = image.shape[:2]
        if y1 - (text_h + pad_local) >= 0:
            tx1 = x1
            ty1 = y1 - (text_h + pad_local)
            ty2 = y1
            text_org = (x1 + 4, y1 - 4)
        else:
            tx1 = x1
            ty1 = y2
            ty2 = y2 + (text_h + pad_local)
            if ty2 > h_img:
                # clamp to image bottom and shift label upwards
                ty2 = h_img
                ty1 = max(0, ty2 - (text_h + pad_local))
            text_org = (x1 + 4, ty2 - 4)

        tx2 = x1 + text_w + pad_local
        if tx2 > w_img:
            tx2 = w_img

        cv2.rectangle(image, (tx1, ty1), (tx2, ty2), box_color_bgr, -1)
        cv2.putText(image, label, text_org, font, desired_scale, text_color_rgb, thickness, cv2.LINE_AA)

    # Save output image with `_header` suffix
    base, ext = os.path.splitext(photo_path)
    out_path = f"{base}_header{ext}"
    if cv2.imwrite(out_path, image):
        print(f"Saved header image: {out_path}")
    else:
        print(f"Failed to save header image: {out_path}")

if __name__ == "__main__":
    main()