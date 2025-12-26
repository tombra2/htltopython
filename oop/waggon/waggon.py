class Waggon:

    def __init__(self,name,weight,year_of_construction):
        self.name = name
        self.weight = weight
        self.year_of_construction = year_of_construction
        self.passengers = 0

    def __str__(self):
       return f"{self.name} | {self.weight} | {self.year_of_construction}"

    def enter(self,person = 1):
        self.passengers +=person
        print(f"Es ist bzw es sind  {person} Person zugestiegen. Personen: {self.passengers}")












