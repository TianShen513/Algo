# --- Configuration ---
# You can easily change these values to generate a different range.

# Settings for the first number in DEF_FUNC(m, n)
M_START = 0
M_END = 40   # The final value for 'm'
M_STEP = 10  # The increment for 'm'

# Settings for the second number in DEF_FUNC(m, n)
N_START = 0
N_END = 800  # The final value for 'n'
N_STEP = 20  # The increment for 'n'


def generate_def_func_lines():
    """
    Generates and prints lines of DEF_FUNC(m, n) macros based on the
    configured ranges and steps.
    """
    print("--- Generated C Macro Definitions ---")
    # Iterate through each 'm' value, which corresponds to a new line.
    # We add M_STEP to M_END in the range to make sure the M_END value is included.
    for m in range(M_START, M_END + M_STEP, M_STEP):
        
        # Create a list to hold all the macro calls for the current line
        line_parts = []
        
        # For the current 'm', iterate through all 'n' values.
        for n in range(N_START, N_END + N_STEP, N_STEP):
            # Format the string and add it to our list
            line_parts.append(f"DEF_FUNC({m}, {n})")
            
        # Join all the individual macro calls with a space and print the result
        print(" ".join(line_parts))
    print("--- End of Generation ---")


# --- Run the generator ---
if __name__ == "__main__":
    generate_def_func_lines()
