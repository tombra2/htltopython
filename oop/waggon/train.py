import waggon

class Train:

    def __init__(self,name):
       self.name = name
       self.waggons = []
       self.weigh_of_train = 200


    def add_waggon(self,empty_waggon ):
        self.waggons.append(empty_waggon)


    def get_total_weight(self):
        total_weight_train = sum(w.weight for w in self.waggons)
        print(total_weight_train)
        return total_weight_train+self.weigh_of_train





    def __str__(self):
        return f"{self.name} | {self.waggons.__str__()}"




