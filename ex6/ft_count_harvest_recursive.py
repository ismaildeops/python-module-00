def count_days(num:int, r:int):
    if(r < num + 1):
        print("Day",r)
    else:
        print("Harvest time!")
        return ;
    count_days(num, r+1)

def ft_count_harvest_recursive():
    num = int(input("Days until harvest: "))
    count_days(num,1)