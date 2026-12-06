from gates import INV, NAND, NOR, Branch
from forward import path_calculations
from backward import backward_pass


# DESIGN 0: TEST
load_capacitance = 20
path  = [INV(), NOR(), NAND(), INV()]
branches = []

print("-- FORWARD PASS --")
f_hat = path_calculations(path, load_capacitance, verbose=True, plot=False, branches=branches)

print("-- BACKWARD PASS --")
backward_pass(path, load_capacitance, f_hat)


# GLOBAL PARAMETERS
load_capacitance = 90

# DESIGN 1: XNOR CIRCUIT
print("\n\n\nDesign 1: XNOR")
path = [INV(), INV(), NAND(), INV(), NOR(), INV(), INV(), NAND(), INV(), NOR()]
branch1 = Branch([NAND(), INV()], 1, 4)
branches = [branch1]

print("-- FORWARD PASS --")
f_hat = path_calculations(path, load_capacitance, verbose=True, plot=True, branches=branches)

print("-- BACKWARD PASS --")
backward_pass(path, load_capacitance, f_hat)






"""
INPUT: WORST PATH (Sequence, gates, current sizing)
OUTPUT: DELAY

forward pass
g = c_in/c_in_inv
p = c_out/c_out_inv
b = (c_path  + c_offpath)/c_path = c_total/c_path

G = prod(g)
B = prod(b)
P = sum(p)
H  = Cload/Cin1(3C)

F = GBH
f_hat = F^(1/N)

D = N * f_hat + P
"""