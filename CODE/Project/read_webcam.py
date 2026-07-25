import cv2

cap = cv2.VideoCapture(0)

while True:
    succerss, img = cap.read()
    if not succerss:
        break
    cv2.imshow("OMKAR", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
