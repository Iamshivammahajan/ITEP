try:
    a = int(input("Enter : "))
    b = int(input("Enter : "))
    c = a / b
    print(f"Result : {c}")

except (ZeroDivisionError) as e:
    print(f"{e.__class__.__name__} Exception occured..")

except:
    print(f"{e.__class__.__name__} Exception occured..")

else:
    print("No exception")

finally:
    print("Finally block executed..")