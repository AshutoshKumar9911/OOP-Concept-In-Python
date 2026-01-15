class Instructor:
    followers = 0 
    def __init__(self,name,address):
        self.name = name 
        self.address = address
    def display(self,subject):
        print(f"Hii Iam {self.name} and I teach {subject}")
    def update_followers(self,follower_name):
        self.followers += 1
instructor_1 = Instructor("Ashutosh","Muzaffarpur")
print(instructor_1.name)
instructor_1.display("Python")
instructor_1.update_followers("Vicky Raj")
print(instructor_1.followers)

