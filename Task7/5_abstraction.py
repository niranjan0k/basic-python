# Abstraction using Abstract Base Class 
from abc import ABC, abstractmethod

class Payment(ABC):
    
    @abstractmethod
    def process_payment(self, amount):
        pass

class CardPayment(Payment):
    def process_payment(self, amount):
        print("Paying via Card - Swapping card or Entering card details")


class UPIPayment(Payment):
    def process_payment(self, amount):
        print("Paying via UPI - Scanning QR")

# Error! You can't create abstract class object
# p = Payment()
# p.process_payment(400)

card = CardPayment()
card.process_payment(500)

upi = UPIPayment()
upi.process_payment(1000)
