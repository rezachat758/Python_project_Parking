import os 

Cars = []
time_car = []
sum_time = 0
sum_min = 0
sum_price = 0
price_park = []
count = 1
while True:
    plak_num = input("Plate : ")
    if not plak_num.strip():
        while True:
            print("----------The value cannot be empty !!!----------")
            plak_num = input("Plate : ")
            if plak_num.strip():
                break

    match plak_num.strip().lower():
        case 'end':
            os.system("cls")
            print("="*60 , "\n")
            for i , n , b in zip(Cars , time_car , price_park):
                if n <= 15:
                    print(f"Car {count} : {i}"," "*15 ,f"Time_park : {n} min" ," "*15 , f"Price_park : {b}")
                else:
                    print(f"Car {count} : {i}"," "*15 ,f"Time_park : {(n + 59) // 60} hour" ," "*15 , f"Price_park : {b}")
                count+=1
            print("="*60 ,"\n")
            if sum_min > 0:
                print("*"*20, f"Sum_Time : {sum_time} hour , {sum_min} min" , "*"*20 ,f" Sum_Price : {sum_price}")
            else:
                print("*"*25, f"Sum_Time : {sum_time} hour" , "*"*25 ,f" Sum_Price : {sum_price}")
            break

    time_stop = input("Minutes parked :")
    if not time_stop.isdigit() or int(time_stop) <= 0:
        while True:
            print("The amount must be a positive integer; please try again !!!")
            time_stop = input("Minutes parked :")
            if time_stop.isdigit() and int(time_stop) > 0:
                break

    item = int(time_stop)
    hour = (item + 59) // 60
    Cars.append(plak_num)
    time_car.append(item)
    if item <= 15:
        sum_min += item
        price_park.append('Free')
    elif 15 < item <= 60:
        sum_time += hour
        price_park.append(20000)
        sum_price += 20000
    elif 60 < item <= 120:
        sum_time += hour
        price_park.append(35000)
        sum_price += 35000
    elif item > 120:
        sum_time += hour
        x = 20000 * 25 // 100
        Next_price = 15000 * hour + x
        if Next_price > 150000:
            Next_price = 150000
            print("Maximum Price !")
        price_park.append(Next_price)
        sum_price += Next_price
