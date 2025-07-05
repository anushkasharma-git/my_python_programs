'''Write a program to receive values of latitude (L1, L2) and longitude (G1, 
G2) in degrees of two places on the earth and output the distance between them in nautical 
miles. The formula for distance in nautical miles is: Distance = 3963 * arccos(sin(L1) * 
sin(L2) + cos(L1) * cos(L2) * cos(G2 - G1))'''

import math

def distance_bwt_l_and_g():

    print("enter the latitudes and longitudes of places in degrees:")
    l1=input("latitude of first place l1:\n")
    g1=input("longitude of first place G1:\n")
    l2=input("latitude of second place l2:\n")
    g2=input("longitude of second place G2:\n")

    try:
        l1,l2,g1,g2=float(l1),float(l2),float(g1),float(g2)
        d=3962*(math.acos(math.sin(l1))*(math.sin(l2)))+(math.cos(l1))*(math.cos(l2))*(math.cos(g2-g1))
        print(f"dist in nautical miles:{d}")

    except Exception as e:
        print(e)

distance_bwt_l_and_g()

#INCOMPLETE
