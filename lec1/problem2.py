Type = input("file name: ")

if Type != Type.replace(".","") :
    name , Type = Type.split(".")
    if Type == "gif" or Type == "jpg" or Type == "jpeg" :
        print(f"image/{Type}")

    elif Type == "pdf" or Type == "pdf" or Type == "pdf":
        print(f"application/{Type}")
    



else :
    print("application/octet-stream")