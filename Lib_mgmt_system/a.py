
'''import phonenumbers
from phonenumbers import geocoder, carrier, timezone

number = phonenumbers.parse("+919529033324")
print("Valid:", phonenumbers.is_valid_number(number))
print("Location:", geocoder.description_for_number(number, "en"))
print("Carrier:", carrier.name_for_number(number, "en"))
print("Timezone:", timezone.time_zones_for_number(number))'''


mobile_num=input("Enter Your Mobile Num : ")

if mobile_num.isdigit():
    if len(mobile_num)==10:
      print(f"+91{mobile_num}")
    else:
       print("TYpe valid num")
else:
   print("Number Contains Digits Only")

