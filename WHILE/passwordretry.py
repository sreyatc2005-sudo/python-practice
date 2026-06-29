crt_password = "123"
password = input("enter password")
while(password!=crt_password):
    print("wrong password")
    password = input("again enter password")
print("successful")