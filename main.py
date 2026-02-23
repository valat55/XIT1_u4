from raster import Raster
from bezier import bezier
from midpoint import bresenham_circle

points = [(0, 0), (499, 499), (0, 499), (499, 0)]

rst = Raster(50, 50, 10)

bezier_curve = bezier(points, 2**16)
rst.draw_points(bezier_curve)

circle = bresenham_circle(25, 25, 10)
rst.draw_blocks(circle)

rst.show()