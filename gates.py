class INV():
    def __init__(self, scale=1):
        self.scale = scale
        self.logical_effort = 1
        self.parasitic_delay = 1
        self.input_cap = 2
        self.output_cap = 1


class NAND():
    def __init__(self, inputs=2, scale=1):
        self.inputs = inputs
        self.scale = scale
        self.input_cap = (inputs+2)
        self.output_cap = 2
        self.logical_effort = (inputs+2)/3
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