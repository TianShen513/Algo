# --- Configuration ---
# You can easily change these values to generate a different range.

# Settings for the first number in DEF_FUNC(m, n)
M_START = 0
M_END = 1000   # The final value for 'm'
M_STEP = 10 # The increment for 'm'

# Settings for the second number in DEF_FUNC(m, n)
N_START = 0
N_END = 1000 # The final value for 'n'
N_STEP = 20 # The increment for 'n'


def generate_def_func_lines():
    """
    Generates and writes lines of DEF_FUNC(m, n) macros to a file.
    """
    output_file = "generated_functions.h"
    with open(output_file, 'w') as f:
        f.write("// --- Configuration ---\n")
        f.write(f"// M_START = {M_START}\n")
        f.write(f"static int m_max = {M_END} ;  // The final value for 'm'\n")
        f.write(f"static int m_step = {M_STEP} ; // The increment for 'm'\n")
        f.write("//\n")
        f.write("// Settings for the second number in DEF_FUNC(m, n)\n")
        f.write(f"// N_START = {N_START}\n")
        f.write(f"static int n_max = {N_END}  ;// The final value for 'n'\n")
        f.write(f"static int n_step = {N_STEP} ; // The increment for 'n'\n")
      

        f.write("//\n")
        f.write("// Generated C Macro Definitions\n")
        # Iterate through each 'm' value, which corresponds to a new line.
        # We add M_STEP to M_END in the range to make sure the M_END value is included.
        for m in range(M_START, M_END + M_STEP, M_STEP):
            
            # Create a list to hold all the macro calls for the current line
            line_parts = []
            
            # For the current 'm', iterate through all 'n' values.
            for n in range(N_START, N_END + N_STEP, N_STEP):
                # Format the string and add it to our list
                line_parts.append(f"DEF_FUNC({m}, {n})")
                
            # Join all the individual macro calls with a space and write to file
            f.write(" ".join(line_parts) + "\n")
        f.write("// End of DEF_FUNC Generation\n\n")
    
    print(f"DEF_FUNC macros written to: {output_file}")
    return output_file


def generate_func_array(output_file):
    """
    Appends a C-style function pointer array initialization to the same file.
    """
    
    all_funcs = []
    # Iterate through all m and n values to collect the function names
    for m in range(M_START, M_END + M_STEP, M_STEP):
        for n in range(N_START, N_END + N_STEP, N_STEP):
            all_funcs.append(f"f_{m}_{n}")

    with open(output_file, 'a') as f:  # Append mode
        f.write("// Generated C Function Pointer Array\n")
        f.write("size_t (*func_array[])(int, int, size_t) = {\n")
        
        # Join all function names with commas and write to file
        # A trailing comma in an initializer list is valid in C.
        f.write("    " + ", ".join(all_funcs) + ",\n")

        f.write("};\n")
        f.write(f"// Total number of functions: {len(all_funcs)}\n")
        f.write("// End of Generation\n")
        f.write(f"static const int exp_num = {len(all_funcs)} ;\n")

    
    print(f"Function pointer array appended to: {output_file}")
    print(f"Total number of functions: {len(all_funcs)}")
   

# --- Run the generator ---
if __name__ == "__main__":
    print("--- Configuration ---")
    print(f"M_START = {M_START}")
    print(f"M_END = {M_END}   # The final value for 'm'")
    print(f"M_STEP = {M_STEP}  # The increment for 'm'")
    print()
    print("# Settings for the second number in DEF_FUNC(m, n)")
    print(f"N_START = {N_START}")
    print(f"N_END = {N_END}  # The final value for 'n'")
    print(f"N_STEP = {N_STEP}  # The increment for 'n'")
    print()
    
    output_file = generate_def_func_lines()
    generate_func_array(output_file)
