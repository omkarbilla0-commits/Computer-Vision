import cv2

img = cv2.imread("../Project/test.jpg")

imgCrop = img[100:200, 50:200]

cv2.imshow("Image", img)
cv2.imshow("ImageCrop", imgCrop)
cv2.waitKey(0)
