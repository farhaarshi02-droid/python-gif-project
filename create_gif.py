import imageio.v3 as iio

filenames = ['image1.png', 'image2.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('cartoon_cat.gif', images, duration=700, loop=0)
