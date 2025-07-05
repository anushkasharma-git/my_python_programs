# Write a program to find the day of the week given the date in the 
# format dd/mm/yyyy. The formula to find the day of the week is:- 
# y0 = y - (14 - m) / 12 - x = y0 + y0 / 4 - y0 / 100 + y0 / 400 - m0 = m + 12 * ((14 - m) / 12) - 2 - d = (d + x + (31 * m0) / 12) % 7 where y is the year, m is the month, and d is the day.