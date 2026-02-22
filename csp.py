
assignment = {}
variables = ['wa', 'nt', 'sa', 'q', 'nsw', 'v', 't']
values = ['red', 'green', 'blue']
graph = {
    'wa': ['nt', 'sa'],
    'nt': ['wa', 'sa', 'q'],
    'sa': ['wa', 'nt', 'q', 'nsw', 'v'],
    'q': ['nt', 'sa', 'nsw'],
    'nsw': ['q', 'sa', 'v'],
    'v': ['sa', 'nsw', 't'],
    't': ['v']
}

csp = {
    'variables': variables,
    'domains': {var: values.copy() for var in variables},
    'neighbors': graph,
    'assignments': assignment
}

def inference(csp, var, value):
    for v in csp['neighbors'][var]:
        if csp['assignments'].get(v) is None:  
            if value in csp['domains'][v]:
                csp['domains'][v].remove(value) 
            if len(csp['domains'][v]) == 0: 
                return 'failure'
    return 'success'

def backtracking_search():
  
    assignment = init_assign(variables)
    csp['assignments'] = assignment
    return backtrack(assignment, csp)

def init_assign(variables):
    
    return {v: None for v in variables}

def backtrack(assignment, csp):
  
    if is_complete(assignment):
        return assignment
    
    var = select_unassigned_variable(csp)
    original_domains = {v: csp['domains'][v].copy() for v in csp['variables']}
    
    for val in values: 
        if is_consistent(var, val, assignment, csp):
            assignment[var] = val
            inferences = inference(csp, var, val)
            if inferences != 'failure':
                result = backtrack(assignment, csp)
                if result is not None:
                    return result
            assignment[var] = None
            csp['domains'] = {v: original_domains[v].copy() for v in csp['variables']}
    
    return None

def is_complete(assignment):
   
    for v in assignment.values():
        if v is None:
            return False
    return True

def select_unassigned_variable(csp):

    min_domain_size = float('inf')
    min_domain_var = None
    for var in csp['variables']:
        if csp['assignments'][var] is None:
            domain_size = len(csp['domains'][var])
            if domain_size < min_domain_size:
                min_domain_size = domain_size
                min_domain_var = var
    return min_domain_var

def is_consistent(var, val, assignment, csp):
  
    for neighbor in csp['neighbors'][var]:
        neighbor_value = assignment.get(neighbor)
        if neighbor_value is not None and neighbor_value == val:
            return False
    return True


if __name__ == "__main__":
    solution = backtracking_search()
    if solution:
        print("Solution found:", solution)
    else:
        print("No solution exists")