DENSITIES = {
    "air": 1.29,
    "rubber": 1.2e3,
    "aluminum": 2.7e3,
    "silver": 10.5e3,
    "cast_iron": 7.8e3,
    "quartz": 2.21e3,
    "tin": 7.3e3,
    "titanium": 4.5e3,
    "steel": 7.7e3,
    "nickel": 8.8e3,
    "gold": 19.3e3,
    "copper": 8.89e3
}

MU_AIR = 0.0182


class Object:
    def __init__(self, radius, velocity, angle, material):
        """
        Initialize an object.

        Arguments:
            radius: (float) Radius of the sphere-shaped object
            velocity: (float) Starting speed of the object
            angle: (int) Angle between direction that the object was thrown and the Earth's horizon
        """
        self.R = radius
        self.v0 = velocity
        self.angle = angle
        if material in DENSITIES.keys():
            self.rho = DENSITIES.get(material)
        else:
            raise ValueError(f"Material {material} not found. Available materials: {list(DENSITIES.keys())}")
