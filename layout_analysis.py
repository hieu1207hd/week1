import os
import cv2
import pandas as pd
from paddleocr import PPStructure

IMAGE_ROOT = "Images"
OUT_IMAGE_ROOT = "Outputs/boxed_images"
CSV_PATH = "Outputs/layout_results.csv"

os.makedirs(OUT_IMAGE_ROOT, exist_ok=True)

engine = PPStructure(
    layout=True,
    ocr=False,
    show_log=False
)

MAP_CLASS = {
    "title": "header",
    "text": "text",
    "figure": "image",
    "table": "text"
}

results = []

for cv_name in os.listdir(IMAGE_ROOT):
    cv_path = os.path.join(IMAGE_ROOT, cv_name)
    if not os.path.isdir(cv_path):
        continue

    out_cv = os.path.join(OUT_IMAGE_ROOT, cv_name)
    os.makedirs(out_cv, exist_ok=True)

    for img_name in os.listdir(cv_path):
        if not img_name.lower().endswith(".png"):
            continue

        img_path = os.path.join(cv_path, img_name)
        img = cv2.imread(img_path)

        layout = engine(img)

        for block in layout:
            cls_raw = block["type"]
            cls = MAP_CLASS.get(cls_raw, "text")
            x1, y1, x2, y2 = map(int, block["bbox"])

            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                img, cls,
                (x1, max(20, y1 - 5)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            results.append({
                "cv": cv_name,
                "image": img_name,
                "class": cls,
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2
            })

        cv2.imwrite(os.path.join(out_cv, img_name), img)
        print(f"Saved {cv_name}/{img_name}")

pd.DataFrame(results).to_csv(CSV_PATH, index=False)
print("DONE Layout Analysis")
