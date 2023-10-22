import numpy as np # numpy used for easier operations on matrices and vectors

# Initializing matrices,vectors, and float variables
A = np.array([[0,1,1,0,0,0],[0,0,1,1,0,0],[1,0,0,0,0,0],[0,1,0,0,1,0],[0,1,0,1,0,1],[0,0,0,0,1,0]]) # Adjacency matrix
# Test case: A = np.array([[0,1,1,1,1,1],[1,0,0,0,0,0],[1,0,0,0,1,0],[1,0,0,0,0,0],[1,0,0,0,0,1],[1,0,0,0,0,0]])
M = A / A.sum(axis=0) # Normalizing A so the sum of each coloumn = 1
r = np.array([[1/6], # Initial rank of web pages; will be updated
              [1/6],
              [1/6],
              [1/6],
              [1/6],
              [1/6]])
s = np.array([[1/6], # Vector equivalent to the initial rank of the web pages; does not change
              [1/6],
              [1/6],
              [1/6],
              [1/6],
              [1/6]])
newr = r.copy() # Creating a copy of r to iteratively update the vector
alpha = .85 # Damping factor
threshold = 1e-6 # When the difference between consecutive r values is < this threshold, r stops being updated
count = 0 # Initializing the number of iterations

# Loop used to iteratively update the values in r and count how many iterations occured
while True:
    newr = alpha * np.dot(M, r) + (1 - alpha) * s # PageRank formula
    
    if np.linalg.norm(newr - r) < threshold: # Checking for convergence
        break
    
    r = newr
    count += 1
    
print(newr,count, "iterations") # Prints the rank of each webpage and how many iterations it took to update r to those values

# Determining the dominant eigenvector based on the largest eigenvalue of M
# ChatGPT was used to generate this code to find the dominant eigenvector
eigenvalues, eigenvectors = np.linalg.eig(M)
dominant_index = np.argmax(eigenvalues)
dominant_eigenvector = eigenvectors[:, dominant_index].reshape(-1,1) 

dominant_eigenvector /= np.sum(dominant_eigenvector) # Normalize the dominant eigenvector (in case it's not normalized)

# Printing the results
print("Dominant Eigenvector:")
print(dominant_eigenvector)
# Comparing with PageRank result
print("PageRank Result:")
print(newr)
# Calculate the absolute difference
difference = np.abs(dominant_eigenvector - newr)
print("Absolute Difference:")
print(difference)
