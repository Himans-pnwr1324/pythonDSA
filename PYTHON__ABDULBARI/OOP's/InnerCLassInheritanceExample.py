class Customer:
    def __init__(self,custid,name,bdno,bstreet,bcity,bcountry,bpin,sdno,sstreet, scity,scountry,spin):
        self.custid = custid
        self.name= name
        self.baddress = self.Address(bdno,bstreet,bcity,bcountry,bpin)
        self.saddress = self.Address(sdno,sstreet,scity,scountry,spin)

    # INNER CLASS
    class Address:
        def __init__(self,doorno,street,city,country,pin):
            self.doorno = doorno
            self.street = street
            self.city = city
            self.country = country
            self.pin = pin
        def Display(self):
            print(self.doorno)
            print(self.street)
            print(self.city)
            print(self.country)
            print(self.pin)

cust = Customer(101,'Himanshu',1000,'abc','doon', 'india',1001, 2000, 'xyz', 'mumbai','india', 2001)
cust.baddress.Display()
#cust.saddress.Display()