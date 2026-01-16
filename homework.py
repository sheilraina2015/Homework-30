class dog:
    species = 'dog'
    def  __init__(self,name,age,breed):
        self.name = name
        self.age = age
        self.breed = breed
        
bob = dog('Bob',10,'Labrador')
cooper = dog('Cooper',15,'Golden Retriever')
print('Bob is a {}'.format(bob.species))
print('Cooper is also a {}'.format(cooper.species))

print('{} is {} years old'.format(bob.name,bob.age))
print('{} is {} years old'.format(cooper.name,cooper.age))