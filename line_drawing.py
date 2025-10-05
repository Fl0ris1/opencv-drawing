#drawing a line on the imagge
import cv2

image=cv2.imread("ash.png")

start_point=(0,0)

end_point=(300,300)

width=10

color=(155,30,240)

image_with_line=cv2.line(image,start_point,end_point,color,width)

cv2.imshow("image with a line",image_with_line)

cv2.waitKey(0)
cv2.destroyAllWindows()

