from math import prod
import matplotlib.pyplot as plt

# -- Minimum Path Delay -- 

def calculate_path_logical_effort(stages, plot): # G
    logical_efforts = [stage.logical_effort for stage in stages]
    if plot:
        plot_data(logical_efforts, "Logical Effort per Stage", "Logical Effort (τ)")
    return prod(logical_efforts)


def calculate_path_parastitic_delay(stages): # P
    parasitic_delays = [stage.parasitic_delay for stage in stages]
    return sum(parasitic_delays)


def calculate_branching_effort(main_path, branch): # b
    if len(branch.path) > len(main_path)-2:
        print("Warning: too many branch stages for main stage!")
        
    main_branch_stages = main_path[branch.start: branch.end]
    main_logical_efforts = [stage.logical_effort for stage in main_branch_stages]
    branch_logical_efforts = [stage.logical_effort for stage in branch.path]
    branching_effort = (sum(main_logical_efforts) + sum(branch_logical_efforts)) / sum(main_logical_efforts)
    return branching_effort


def calculate_path_branching_effort(branching_efforts: list[float]) -> float: # B
    return prod(branching_efforts)


def calculate_path_electrical_effort(first_gate, load): # H
    return load/first_gate.input_cap


def calculate_path_effort(path_logical_effort, path_electrical_effort, path_branching_effort=1): # F
    return path_logical_effort * path_electrical_effort * path_branching_effort


def calculate_best_stage_effort(path_effort, stages): # f^
    return path_effort**(1/stages)


def calculate_min_path_delay(minimum_delay, parasitic_delay, stages):
    return stages*minimum_delay + parasitic_delay

# -- Actual Path Delay -- 

def calculate_electrical_effort_local(path, branches):
    """ Sets the electrical effort of each stage class based on surrounding gates
    and internal input capaciatance. Can only handle up to one branch at a time"""
    
    branch_start_nodes = [branch.start for branch in branches]
    branch_end_nodes = [branch.end for branch in branches]

    for i, stage in enumerate(path):
        if i in branch_start_nodes: # Branch starts at node  i
            gate_index = branch_start_nodes.index(i)
            stage.electrical_effort = (path[i+1].input_cap+branches.path[gate_index])/stage.input_cap
        elif i in branch_end_nodes: # Branch terminates at node i
            gate_index = branch_end_nodes.index(i)
            stage.electrical_effort = path[i+1].input_cap/(stage.input_cap+branches.path[gate_index])
        else: # No branches
            stage.electrical_effort = path[i+1].input_cap/stage.input_cap



def calculate_path_delay_actual(stages):
    delays = [stage.delay for stage in stages]
    return sum(delays)

def plot_data(data, title, ylabel):
    plt.plot(data)
    plt.title(title)
    plt.xlabel('Stage')
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.show()




def path_calculations(path, load_capacitance, verbose=False, plot=False, branches=[]):
    number_of_stages = len(path)
    print(f"Number of Stages: {number_of_stages}")
    if branches != []:
        branching_efforts = []
        for branch in branches:
            branching_efforts.append(calculate_branching_effort(path, branch))
        print(f"Branching Efforts: {branching_efforts}")
        path_branching_effort = calculate_path_branching_effort(branching_efforts)
        print(f"Path Branching Effort: {path_branching_effort}")

    path_logical_effort = calculate_path_logical_effort(path, plot)
    path_parasitic_delay = calculate_path_parastitic_delay(path)
    path_electrical_effort = 2 # calculate_path_electrical_effort(path[0], load_capacitance)
    path_effort = calculate_path_effort(path_logical_effort, path_electrical_effort)
    best_stage_effort = calculate_best_stage_effort(path_effort, number_of_stages)
    minimum_path_delay  = calculate_min_path_delay(best_stage_effort, path_parasitic_delay, number_of_stages)

    if verbose:
        print(f"Path Logical Effort: {path_logical_effort}")
        print(f"Path Parasitic Delay: {path_parasitic_delay}")
        print(f"Path Electrical Effort: {path_electrical_effort}")
        print(f"Path Effort: {path_effort}")
        print(f"Path Best Stage Effort: {best_stage_effort}")
        print(f"Minimum Path Delay: {minimum_path_delay}")
    
    return best_stage_effort

