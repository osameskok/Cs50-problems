def main():
    time = input("what time is it? ") ##:##
    time = convert(time)

    if 7 < time < 8:
        print("breakfast time")

    elif 12 < time < 13 :
        print("lunch time")

    elif 18 < time < 19:
        print("dinner time")     

def convert(time):
    h , m = time.split(":") # h -->hour , m --> munite
    time = float(h) + float(m)/60
    return time



if __name__ == "__main__":
    main()






#breakfast between 7:00 and 8:00,lunch between 12:00 and 13:00 and dinner between 18:00 and 19:00