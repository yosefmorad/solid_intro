from Liskov.units import Units
from Liskov.GroundUnit import GroundUnit

class  Tank(GroundUnit ,Units ):
    pass
l= Tank()
print(l.strin())
