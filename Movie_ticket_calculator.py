base_price=int(input("enter a base price:\n"))
age=int(input("enter age:\n"))
seat_type=input("enter a seat type:\n")
show_time=input("enter a show time:\n")


if age>17:
    print("user is eligible to book a ticket")
if age>=21:
    print("user is eligible for evening show")
else:
    print("user is not eligible for evening shows")  
is_member=False
is_weekend=False
discount=0
if is_member and age>=21:
    discount=3
    print("user qualifies for membership discount") 
else:
    print("user does not qualify for membership discount")
print("Discount:",discount)
extra_charges=0
if is_weekend or show_time=='Evening':  
    extra_charges=2 
    print("extra charges will be added")
else:
    print("no extra charges will be applied")
print("Extra charges:",extra_charges)
if age>=21 or age>=18 and (show_time!='Evening' or is_member):
    print("ticket booking condition satisfied")
    service_charges=0
    if seat_type=='Premium':
        service_charges=5
    elif seat_type=='Gold':
        service_charges=3
    else:
        service_charges=1 
    print("service charges:",service_charges)
    final_price=base_price+extra_charges+service_charges-discount
    print(f"final price of ticket:{final_price:.2f}")
else:
    print("ticket booking failed due to restrictions..")                                                                                                       

                                             
