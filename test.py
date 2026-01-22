from paddleocr import PPStructure
import cv2

engine = PPStructure(layout=True, ocr=False, show_log=False)

img = cv2.imread("D:/Project/Intern Project/weak_1/Images/01_-_Bui_Duy_An/page_1.png")
res = engine(img)

print(res)
