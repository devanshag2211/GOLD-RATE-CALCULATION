import requests
API_KEY = "API-KEY"
#URL = "https://www.goldapi.io/api/price/XAU/INR"
URL = "https://www.goldapi.io/api/XAU/INR"
headers = {
    "x-access-token": API_KEY,
    "Content-Type": "application/json"
}
response = requests.get(URL, headers=headers)
response.raise_for_status()
data = response.json()
#rate_24kk = data["price"] / 31.1034768
rate_24kk = data["price_gram_24k"]
Import_duty = (15/100)
rate_24k = rate_24kk + (rate_24kk*Import_duty)

Weight =float(input("Enter the weight of the gold:- "))
Purity = int(input("Enter the purity of gold:- "))
Making_rate = float(input("Enter the making of the gold in percentage:- "))
GST = float(input("Enter the GST:- "))
actual_24K_weight = Weight*(Purity/24)
gold_price = (actual_24K_weight*rate_24k)
making = gold_price*(Making_rate/100)
total_jwellery_price = (gold_price) + making
GST_charged = ((GST/100)*total_jwellery_price)
Total_bill =   total_jwellery_price + GST_charged
print("-----------------------------------------------------")
print(f"Today's Gold Rate is: ₹{rate_24k:.3f} per gram")
print(f"Jwellery's Gold Price is: ₹{gold_price:.3f}")
print(f"Making charges of jwellery: ₹{making:.3f}")
print(f"GST on Jwellery is: ₹{GST_charged:.3f}")
print(f"Total Price to be paid:- ₹{Total_bill:.3f}")
print("-----------------------------------------------------")
print("THANK YOU FOR SHOPPING WITH US!") 
print("-----------------------------------------------------")
