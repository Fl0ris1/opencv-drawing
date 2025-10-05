#image with text

import cv2

image=cv2.imread("pikachu.png")

font=cv2.FONT_HERSHEY_SIMPLEX

org=(100,100)

scale=1

color=(123,25,249)

width=3

image_with_text=cv2.putText(image,"python",org,font,scale,color,width,cv2.LINE_AA)

cv2.imshow("image with text",image_with_text)

cv2.waitKey(0)
cv2.destroyAllWindows()