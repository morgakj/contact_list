class Contacts:
    def __init__(self):
        self.contact_list ={}
    

    def add_contact(self, name, number):
        if name  not in self.contact_list:
            self.contact_list[name]=number
            return f"{name} is added successfully"
        else:
            return f"{name} already exist"
    def del_contact( self,name):
        if name  in self.contact_list:
            self.contact_list.pop(name)
            return f"{name} was deleted successfully"
        else:
            return f"{name} already exist"
    def search_contact(self, name):
        if name in self.contact_list:
            return f"{name} exist in the contact"
        else:
            return f"{name} not found"
    def contac_list(self):
        return self.contact_list
contact=Contacts()
print(contact.__dict__)
print(contact.add_contact("mary", "090123456789"))
print(contact.add_contact("justice", "080222233344"))
print(contact.add_contact("john", "0701234566677"))
print(contact.add_contact("mummy", "070123456283373"))
print(contact.add_contact("yusuf","090282838381234"))
print(contact.add_contact("yusuf","090282838334"))
print(contact.del_contact("mummy"))
print(contact.search_contact('mary'))
print(contact.search_contact("joe"))
print(contact.contac_list())



