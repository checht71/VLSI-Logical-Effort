# cin = g * cout / f^

def calculate_cin(cout, g, f_hat):
    return round(g * cout / f_hat)

def backward_pass(path, load_capacitance, f_hat):
    new_cin_values = []
    reversed_path = list(reversed(path))
    for i, stage in enumerate(reversed_path):
        if i == 0:
            new_cin_values.append(calculate_cin(stage.output_cap, load_capacitance, f_hat))
        else:
            previous_cin_value = new_cin_values[-1]
            new_cin_values.append(calculate_cin(previous_cin_value, stage.logical_effort, f_hat))
    
    new_cin_values = list(reversed(new_cin_values))
    print(f"New Cin Values {new_cin_values}")