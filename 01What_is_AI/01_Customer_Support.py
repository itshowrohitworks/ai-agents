"""
Tradition Rule based AI approach:
A simple rule based customer support system.
"""

def customer_support(message):

    if "price" in message.lower():
        return "Please Check our Pricing Page!"

    elif "timing" in message.lower():
        return "We are open from 9AM to 6PM!"

    elif "location" in message.lower():
        return "We are located in Navi Mumbai!"

    else:
        return "Please contact our support team!"


print(customer_support("Hello, I wanted to ask about the price of your product!"))