import cv2
source="download1.jpg"
destination="newImage.jpg"
src=cv2.imread(source,cv2.IMREAD_UNCHANGED)
# cv2.imshow('image',src)

scale_percent = 50

new_width = int(src.shape[1] * scale_percent / 100)
new_height = int(src.shape[1] * scale_percent / 100)

output = cv2.resize(src, (new_width, new_height))

cv2.imwrite(destination, output)
cv2.waitKey(0)








