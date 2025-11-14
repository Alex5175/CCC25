def readLines(path): 
    with open(path, "r") as f:
        lines = f.readlines()
        for i in range(len(lines)):
            lines[i] = lines[i].removesuffix("\n")
    return lines

def writeLines(path, line): 
    with open(path, "a") as f:
        f.write(line)

def solve():
    # Read input
    input_lines = readLines("level5_0_example.in")
    
    idx = 0
    N = int(input_lines[idx]); idx += 1
    
    results = []
    
    for _ in range(N):
        # Read space station position and time limit
        station_line = input_lines[idx]; idx += 1
        station_parts = station_line.split()
        station_coords = station_parts[0]
        station_x, station_y = map(int, station_coords.split(','))
        
        # Read asteroid position
        asteroid_line = input_lines[idx]; idx += 1
        asteroid_x, asteroid_y = map(int, asteroid_line.split(','))
        
        # Generate safe path from (0,0) to (station_x, station_y)
        x_sequence = []
        y_sequence = []
        
        current_x, current_y = 0, 0
        
        # Function to check if a position is safe
        def is_safe(x, y):
            return abs(x - asteroid_x) > 2 or abs(y - asteroid_y) > 2
        
        # Move to target
        while current_x != station_x or current_y != station_y:
            # Try to move in x direction first if needed
            if current_x != station_x:
                next_x = current_x + (1 if current_x < station_x else -1)
                if is_safe(next_x, current_y):
                    current_x = next_x
                    x_sequence.append(current_x)
                    y_sequence.append(current_y)
                    continue
            
            # If x move not possible or not needed, try y direction
            if current_y != station_y:
                next_y = current_y + (1 if current_y < station_y else -1)
                if is_safe(current_x, next_y):
                    current_y = next_y
                    x_sequence.append(current_x)
                    y_sequence.append(current_y)
                    continue
            
            # If neither direct move is safe, we need to detour
            # Try moving away from asteroid in x direction
            if current_x != station_x:
                next_x = current_x + (1 if current_x < station_x else -1)
                # Try different y positions for detour
                for detour_y in [current_y + 1, current_y - 1, current_y + 2, current_y - 2]:
                    if is_safe(next_x, detour_y) and is_safe(current_x, detour_y):
                        # Move to detour y first
                        current_y = detour_y
                        x_sequence.append(current_x)
                        y_sequence.append(current_y)
                        break
                else:
                    # If no detour found, we have to risk it (shouldn't happen with proper spacing)
                    current_x = next_x
                    x_sequence.append(current_x)
                    y_sequence.append(current_y)
            else:
                # Only need to move in y direction
                next_y = current_y + (1 if current_y < station_y else -1)
                # Try different x positions for detour
                for detour_x in [current_x + 1, current_x - 1, current_x + 2, current_x - 2]:
                    if is_safe(detour_x, next_y) and is_safe(detour_x, current_y):
                        # Move to detour x first
                        current_x = detour_x
                        x_sequence.append(current_x)
                        y_sequence.append(current_y)
                        break
                else:
                    # If no detour found, we have to risk it
                    current_y = next_y
                    x_sequence.append(current_x)
                    y_sequence.append(current_y)
        
        # Add results
        results.append(" ".join(map(str, x_sequence)))
        results.append(" ".join(map(str, y_sequence)))
        results.append("")
    
    # Write output
    output_path = "output.txt"
    
    # Clear output file first
    with open(output_path, "w") as f:
        f.write("")
    
    # Write all results
    for i, result in enumerate(results):
        writeLines(output_path, result)
        if i < len(results) - 1:
            writeLines(output_path, "\n")

if __name__ == "__main__":
    solve()