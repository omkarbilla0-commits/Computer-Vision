import cv2

img = cv2.imread("../Project/test.jpg")
imgBlur = cv2.GaussianBlur(img,(15,15),sigmaX=0)


cv2.imshow("Image", img)
cv2.imshow("ImageBlur", imgBlur)
cv2.waitKey(0)
