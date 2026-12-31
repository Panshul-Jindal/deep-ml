
from collections import Counter

def confusion_matrix(data):
    tp =0 
    fn = 0 
    fp = 0 
    tn = 0 
    for y,y_hat in data:
        if y == y_hat:
            if y == 1:
                tp +=1
            else:
                tn+=1

        else:
            if y ==1:
                fn +=1
            else:
                fp+=1
    return [[tp,fn],[fp,tn]]


