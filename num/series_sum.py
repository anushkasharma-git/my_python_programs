#write a prg to calculate sum of series 1+1/2+1/3...+1/n
#where n is entered by user
def series_sum():
    n=input("enter the terminating denominator: ")
    s=0
    try:
        n=int(n)
        for i in range(1,n+1):
            s=s+(1/i)
        print(f"sum of the series={s}")
    except Exception as e:
        print(e)
    series_sum()
series_sum()
    
