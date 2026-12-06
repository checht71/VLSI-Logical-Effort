class INV():
    def __init__(self, scale=1):
        self.scale = scale
        self.logical_effort = 1
        self.parasitic_delay = 1
        self.input_cap = 2
        self.output_cap = 1


class NAND:
    def __init__(self, input_cap=None, inputs=2, scale=1):
        self.inputs = inputs
        self.scale = scale
        self.input_cap = self.define_input_cap(input_cap, inputs)
        self.output_cap = 2
        self.logical_effort = self.input_cap / 3
        self.parasitic_delay = inputs

    def define_input_cap(self, input_cap, inputs):
        if input_cap is None:
            return inputs + 2
        return input_cap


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