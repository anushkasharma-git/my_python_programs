# In the digital world, colors are specified in Red-Green-Blue (RGB)
# format, with values of R, G, B varying on an integer scale from
# 0 to 255. In print publishing, the colors are mentioned in
#  Cyan-Magenta-Yellow-Black (CMYK) format, with values of 
# C, M, Y, K varying on a real scale from 0.0 to 1.0. 
# Write a program that helps a user to convert RGB color values
#  to CMYK color as per the following formulas: - White = max(Red/255,
#  Green/255, Blue/255) - Cyan = (White - Red/255) / 
# White - Magenta = (White - Green/255) / 
# White - Yellow = (White - Blue/255) / 
# White - Black = 1 - White Note that if the RGB values are all 0,
#  then the CMY values are all 0 and K is 1.0.

c=input("enter the colour of your choice")