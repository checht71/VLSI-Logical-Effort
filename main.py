from gates import INV, NAND, NOR, Branch
from forward import path_calculations
from backward import backward_pass


def perform_calculations(path, load_capacitance, verbose=True, plot=False, branches=[], epochs=1):
    for epoch in range(epochs):
        print(f"\n\nPass: {epoch+1}")
        print("\n-- FORWARD PASS --")
        f_hat = path_calculations(path, load_capacitance, verbose, plot, branches)

        print("\n-- BACKWARD PASS --")
        backward_pass(path, load_capacitance, f_hat)


# DESIGN 0: TEST
load_capacitance = 20
path  = [INV(), NOR(), NAND(), INV()]
branches = []

perform_calculations(path, load_capacitance, branches=branches, epochs=1)

exit()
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