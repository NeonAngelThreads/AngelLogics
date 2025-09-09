from pysat.formula import CNF
from pysat.solvers import Solver

cnf = CNF(from_clauses=[[-3, -4, 2]])

solver = Solver(bootstrap_with=cnf)

satisfy = solver.solve(assumptions=[3, 4, 2])

print(satisfy)