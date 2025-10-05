#drawing a rectangle on an image
import cv2

image=cv2.imread("pikachu.png")

start_point=(5,5)

end_point=(300,300)

color=(30,100,120)

width=5

image_rectangle=cv2.rectangle(image,start_point,end_point,color,width)

cv2.imshow("image with a rectangle", image_rectangle)

cv2.waitKey(0)
cv2.destroyAllWindows()