# get the class name of an instance

class Smartphone:
    def name(self,name):
        return name
    
s1 = Smartphone()
print (s1.__class__.__name__)