def maximal_rectangle(matrix):
   
    if not matrix or not matrix[0]:
        return 0
    
    rows, cols = len(matrix), len(matrix[0])
    heights = [0] * cols
    max_area = 0
    
    for row in range(rows):
        # Update the heights array for the current row
        for col in range(cols):
            if matrix[row][col] == '1':
                heights[col] += 1
            else:
                heights[col] = 0
        
        # Calculate the maximum rectangle area for the current histogram
        max_area = max(max_area, largest_rectangle_in_histogram(heights))
    
    return max_area

def largest_rectangle_in_histogram(heights):
    
    stack = []
    max_area = 0
    i = 0
    
    while i < len(heights):
        # If stack is empty or current height is greater than or equal to the height at the top of the stack
        if not stack or heights[i] >= heights[stack[-1]]:
            stack.append(i)
            i += 1
        else:
            # Pop the top of the stack and calculate the area
            top = stack.pop()
            
            # Calculate width: if stack is empty, width is i, otherwise it's (i - stack[-1] - 1)
            width = i if not stack else i - stack[-1] - 1
            area = heights[top] * width
            max_area = max(max_area, area)
    
    # Process the remaining elements in the stack
    while stack:
        top = stack.pop()
        width = len(heights) if not stack else len(heights) - stack[-1] - 1
        area = heights[top] * width
        max_area = max(max_area, area)
    
    return max_area

# Example usage
def main():
    # Example from the problem statement
    matrix = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "0"],
        ["1", "1", "1", "1", "0"]
    ]
    
    result = maximal_rectangle(matrix)
    print(f"The area of the largest rectangle containing only 1's is: {result}")

if __name__ == "__main__":
    main()