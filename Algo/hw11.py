import sys
from collections import defaultdict

def main():
    n = int(sys.stdin.readline())
    m = int(sys.stdin.readline())
    clauses = []
    variable_to_clauses = defaultdict(list)
    for idx in range(m):
        parts = list(map(int, sys.stdin.readline().split()))
        lits = []
        for num in parts:
            s = 1 if num > 0 else -1
            var = abs(num)
            lits.append((s, var))
        clauses.append(lits)
        for s, var in lits:
            variable_to_clauses[var].append(idx)
    
    assignment = {}
    for var in range(1, n + 1):
        sum1 = 0.0  # Expected sum if assign 1
        sum2 = 0.0  # Expected sum if assign -1
        for clause_idx in variable_to_clauses[var]:
            clause = clauses[clause_idx]
            satisfied = False
            # Check if any variable < var in clause is already satisfied
            for s, v in clause:
                if v < var and v in assignment:
                    val = assignment[v]
                    if s * val > 0:
                        satisfied = True
                        break
            if satisfied:
                sum1 += 1.0
                sum2 += 1.0
                continue
            
            # Check if assigning var to 1 or -1 satisfies any of its literals in the clause
            clause_sat1 = False
            clause_sat2 = False
            for s, v in clause:
                if v == var:
                    if s * 1 > 0:
                        clause_sat1 = True
                    if s * (-1) > 0:
                        clause_sat2 = True
                    # Break early if both are true (unlikely but possible)
                    if clause_sat1 and clause_sat2:
                        break
            
            # Count variables in clause > var
            count = 0
            for s, v in clause:
                if v > var:
                    count += 1
            
            # Update sums
            if clause_sat1:
                sum1 += 1.0
            else:
                sum1 += (1.0 - (0.5 ** count))
            
            if clause_sat2:
                sum2 += 1.0
            else:
                sum2 += (1.0 - (0.5 ** count))
        
        # Choose the assignment with higher sum
        if sum1 >= sum2:
            assignment[var] = 1
        else:
            assignment[var] = -1
    
    # Generate the output
    output = [str(assignment.get(i, 1)) for i in range(1, n + 1)]
    print(' '.join(output))

if __name__ == "__main__":
    main()