crt_username = "password"
crt_password = "password"
username = input("enter username!!!!")
password = input("enter password!!!!")

if username==crt_username and password==crt_password:
    print("login successful")
elif username==crt_username:
    print("incorrect password")
else:
    print("user not found")
