import numpy as np, math; from .vectors import Vector;

class ParticleLike:
    def __init__(self, x_pos: float, y_pos: float, z_pos: float, mass: float):
        from .forces import Force, NetForce
        self.net_force = NetForce( 0 , 0, 0)
        self.force_list = []
        self.position = Vector("position", x_pos, y_pos, z_pos) #in a future update position vectors may become a separate class with 4th element for time
        self.velocity = Vector("velocity", 0 , 0 , 0)
        self.acceleration = Vector("acceleration", 0 , 0 , 0)
        if mass <= 0:
            raise ValueError("Mass must be greater than zero")
        else:
            self.mass = mass

    def update_net_force(self):
        from .forces import Force, NetForce
        self.net_force.vector = np.array([[0,0,0,]])
        for i in self.force_list:
            if type(i) == Force:
                self.net_force.vector += i.vector
        self.update_acceleration()

    def update_acceleration(self):
        from .forces import Force, NetForce
        self.acceleration = self.net_force.second_law(self.mass)

    def update_velocity(self, time_step):
        self.velocity = self.boost(self.velocity, self.acceleration, time_step)
        
    def update_position(self, time_step):
        self.position = self.boost(self.position, self.velocity, time_step)
 
    def boost(self, vec: Vector, tool_vec: Vector, factor: float):
        temp = tool_vec
        temp = temp * factor
        vec = vec + temp
        return vec


