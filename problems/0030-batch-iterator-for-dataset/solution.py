import numpy as np

def batch_iterator(X, y=None, batch_size=64):
	# Your code here

	ans = []
    n = len(X)
    for i in range(0,n,batch_size):
        batch =[]
        for x in range(batch_size):
            if i+x< n:
                batch.append(X[i+x])
        temp_ans = []
        temp_ans.append(batch)
        if y is not None:
			
         
            temp_ans.append([y[i+x] for x in range(batch_size) if i + x < n])
        ans.append(temp_ans)
    return ans	
