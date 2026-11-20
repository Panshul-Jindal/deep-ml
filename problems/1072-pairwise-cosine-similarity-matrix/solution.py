import numpy as np

def pairwise_cosine_similarity(X):  
    X = np.array(X)
    N= len(X)
    S = np.zeros(shape=(N,N))  
    for i in range(N):
        for j in range(N):
            x_i =X[i,:]
            x_j = X[j,:]
            l_x_i = np.linalg.norm(x_i,ord =2)
            l_x_j = np.linalg.norm(x_j,ord =2)
            if l_x_i == 0 or l_x_j ==0:
                S[i][j] =0 
            else:
                S[i][j] =( x_i @ x_j)/ (l_x_i*l_x_j)
    return S.tolist()