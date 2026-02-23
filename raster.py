from PIL import Image
import matplotlib.pyplot as plt


class Raster:

    def __init__(self, width, height, scale):

        self.image = Image.new(
            "RGB",
            (width * scale, height * scale),
            (255, 255, 255)
        )
        self.pixels = self.image.load()
        self.scale = scale
        self.height = height
        self.width = width
        self._draw_grid()

    def _draw_grid(self):
        for gx in range(0, self.width * self.scale, self.scale):
            for y in range(self.height * self.scale):
                self.pixels[gx, y] = (220, 220, 220)

        for gy in range(0, self.height * self.scale, self.scale):
            for x in range(self.width * self.scale):
                self.pixels[x, gy] = (220, 220, 220)

    def show(self, title="Raster"):
        plt.figure()
        plt.imshow(self.image)
        plt.axis("off")
        plt.title(title)
        plt.show()

    def draw_points(self, points):
        for x, y in points:
            self.pixels[x, y] = (0, 0, 0)

    def _put_block(self, x: int, y: int):

        ox = x * self.scale
        oy = y * self.scale

        for yy in range(oy + 1, oy + self.scale):
            for xx in range(ox + 1, ox + self.scale):
                if 0 <= xx < self.width * self.scale and 0 <= yy < self.height * self.scale:
                    self.pixels[xx, yy] = (0, 0, 0)

    def draw_blocks(self, points):
        for x, y in points:
            if 0 <= x < self.width and 0 <= y < self.height:
                self._put_block(x, y)