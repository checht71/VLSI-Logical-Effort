# cin = g * cout / f^

def calculate_cin(cout, g, f_hat):
    return g * cout / f_hat

def backward_pass(path, load_capacitance, f_hat):
    new_cin_values = []
    reversed_path = list(reversed(path))
    for i, stage in enumerate(reversed_path):
        previous_stage = reversed_path[i - 1]
        if i == 0:
            new_cin_values.append(calculate_cin(stage.output_cap, load_capacitance, f_hat))
        else:
            new_cin_values.append(calculate_cin(stage.output_cap, previous_stage.logical_effort, f_hat))
    
    new_cin_values = list(reversed(new_cin_values))
    print(f"New Cin Values {new_cin_values}")