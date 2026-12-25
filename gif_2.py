import imageio.v3 as iio
filenames=['i1.jpg','i2.jpg']
images=[]
for f in filenames:
    images.append(iio.imread(f))
iio.imwrite('cute.gif',images,duration=500,loop=0)