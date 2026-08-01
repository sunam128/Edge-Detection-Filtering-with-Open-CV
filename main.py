import cv2
# Read the image
img = cv2.imread("image.png")
if img is None:  # Image not found
    print("Image Not Found")
    exit()
print(img.shape)
# Draw a rectangle
cv2.rectangle(img, (80, 70), (300, 220), (50, 180, 250), 8)
# Filled circle
cv2.circle(img, (420, 180), 50, (0, 255, 255), -1)
# Outlined circle
cv2.circle(img, (620, 320), 90, (255, 0, 150), 5)
# Line
cv2.line(img, (100, 400), (500, 430), (255, 255, 0), 6)
# Arrowed line
cv2.arrowedLine(img, (600, 60), (250, 500), (0, 150, 0), 7, cv2.LINE_AA, 0, 0.3)
# Text
cv2.putText(
    img,
    "OpenCV",
    (350, 550),
    cv2.FONT_HERSHEY_DUPLEX,
    1.8,
    (255, 100, 50),
    3,
    cv2.LINE_AA
)
# Display image
cv2.imshow("Annotated Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()