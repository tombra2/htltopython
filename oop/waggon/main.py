from train import *
from waggon import *

from oop.waggon import train

ice_555 = Train("ICE_555")

w1 = Waggon("Waggon1", 60, 1991)
w2 = Waggon("Waggon2", 60, 1991)


ice_555.waggons.append(w1)
ice_555.waggons.append(w2)

w1.enter()
w1.enter(10)

weigh_of_train = ice_555.get_total_weight()
print(weigh_of_train)
