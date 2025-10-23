class Ticket_platform:
    maxinum_ticket_to_purchase =10
    def __init__(self,name,number_ticket):
        self.name =name
        self.number_ticket =number_ticket
    def purchase_ticket(self,name,number):
        if self.number_ticket <=0:
            return f"{name} sorry ticket thas been boked all "
        elif number > self.maxinum_ticket_to_purchase:
            return f"you have  exceed your purchase limit {self.maxinum_ticket_to_purchase}"
        elif number > self.number_ticket:
            return f"out of range the number of ticket is not up to :{number}"
         
        #next thing to add is the maximum ticket a particular person can purchase at a time
        
         
    
        else:
            if number<= self.number_ticket:
                self.number_ticket -=number
                return f"congratulations {name} you purchase:{number} ticket slots"
    def checked_ticket_bal(self):
        return f"the remaining ticket is {self.number_ticket}"
ticket =Ticket_platform("justice",50)
print(ticket.purchase_ticket("justice",8))
print(ticket.checked_ticket_bal())
print(ticket.purchase_ticket("jug",2000))
print(ticket.purchase_ticket("yusuf",5))
print(ticket.checked_ticket_bal())
print(ticket.purchase_ticket("joe",10))
print(ticket.checked_ticket_bal())

print(ticket.purchase_ticket('job',7))
print(ticket.purchase_ticket('job',1))
print(ticket.purchase_ticket("morgak",10))
print(ticket.purchase_ticket("johnah",9))
print(ticket.purchase_ticket("jeo",1))

print(ticket.checked_ticket_bal())

