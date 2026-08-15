from flask import Flask, render_template, request, jsonify
from requests import get
from pprint import PrettyPrinter
app = Flask(__name__)
API_KEY = "6ab8e4a3a3635a03db7bf8ac"
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
printer = PrettyPrinter()

def get_data():
    try:
        response = get(BASE_URL)
        response.raise_for_status()  # Raises error for bad status codes
        return response.json()
    except Exception as e:
        print("Error fetching data:", e)
        return None


def get_currencies():
    data = get(BASE_URL).json()
    rate = data["conversion_rates"]
    currencies = list(rate.items())
    currencies.sort()
    return currencies
def print_currencies(currencies):
    for currency,rate in currencies:
        print(f"{currency} : {rate}")

def get_rate(currency1, currency2):
    data = get(BASE_URL).json()
    rate = data["conversion_rates"]

    if currency1 not in rate or currency2 not in rate:
        print("Invalid currency code")
        return None

    return rate[currency2] / rate[currency1]



def convert(currency1, currency2, amount):
    rate = get_rate(currency1,currency2)
    if rate is None:
        return
    converted_amount = amount * rate
    print (f"{amount} {currency1} is equal to {converted_amount} {currency2}")
    return converted_amount
@app.route("/convert", methods=["POST"])
def convert_route():
    data = request.get_json()
    amount = data["amount"]
    currency1 = data["currency1"]
    currency2 = data["currency2"]

    converted_amount = convert(currency1, currency2, amount)
    if converted_amount is None:
        return jsonify({"error": "Invalid currency codes"}), 400

    return jsonify({
        "amount": amount,
        "currency1": currency1,
        "currency2": currency2,
        "converted_amount": converted_amount
    })
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/currencies", methods=["GET"])
def currencies_route():
    currencies = get_currencies()
    return jsonify(currencies)
if __name__ == "__main__":
    app.run(debug=True)


def main():

        data = get_data()
        if not data:
           return  #EXIT IF DATA FETCH FAILED

        rate = data["conversion_rates"]
        
        
while True:
        command = input("Enter command (convert/exit):").strip().lower()
        if command == "exit":
            break
        elif command == "convert":
            currency1 = input("Enter source currency code:").strip().upper()
            currency2 = input("Enter target currency code:").strip().upper()
            amount = float(input("Enter amount to convert:").strip())
            convert(currency1,currency2,amount)
        elif command == "list":
            currencies = get_currencies()
            print_currencies(currencies)
        else:
            print("Unknown command, please try again")
