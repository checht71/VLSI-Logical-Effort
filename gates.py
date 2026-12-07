class INV():

    PMOS_DEFAULT = 2
    NMOS_DEFAULT = 1
    LOGICAL_EFFORT_DEFAULT = 1
    INPUT_CAP_DEFAULT = 2

    def __init__(self, scale=1):
        self.scale = scale
        self.input_cap = self.PMOS_DEFAULT
        self.output_cap = self.NMOS_DEFAULT
        self.logical_effort = 1
        self.parasitic_delay = 1
        self.pmos_size = self.PMOS_DEFAULT
        self.nmos_size = self.NMOS_DEFAULT
        self.delay = None
        self.electrical_effort = 1
    
    def calculate_new_size(new_cin):
        self.scale = new_cin/(NMOS_DEFAULT  + PMOS_DEFAULT)
        self.pmos_size = PMOS_DEFAULT * self.scale
        self.nmos_size = NMOS_DEFAULT * self.scale
        self.input_cap = new_cin


class NAND:
    def __init__(self, input_cap=None, inputs=2, scale=1):
        self.inputs = inputs
        self.scale = scale
        self.input_cap = inputs + 2
        self.output_cap = 2
        self.logical_effort = (inputs + 2) / 3
        self.parasitic_delay = inputs


class NOR():
    def __init__(self, inputs=2, scale=1):
        self.inputs = inputs
        self.scale = scale
        self.logical_effort = (2*inputs+1)/3
        self.parasitic_delay = inputs
        self.input_cap = (2*inputs+1)
        self.output_cap = 1


class Branch():
    def __init__(self, path, start, end):
        self.path = path
        self.start = start
        self.end = end