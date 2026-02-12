import cv2
image_path = '1.jpg'
img = cv2.imread(image_path)


cv2.imwrite('original.jpg', img)
print("原图已保存为：original.jpg")


gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite('gray.jpg', gray)
print("灰度图已保存为：gray.jpg")


ret, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite('binary.jpg', binary)
print(f"二值化图已保存为：binary.jpg（Otsu 自动阈值 = {ret}）")

print("处理完成")