import numpy as np

def compute_tpr_fpr(y_true, y_pred):
    """
    Compute TPR and FPR from true and predicted binary labels.

    Args:
        y_true (array-like): Ground-truth labels (0 or 1).
        y_pred (array-like): Predicted labels (0 or 1).

    Returns:
        tuple: (tpr, fpr) as Python floats.
    """
    # TODO: compute TP, FN, FP, TN then TPR and FPR
    tp =0 
    fn = 0 
    fp = 0 
    tn = 0 
    for y,y_hat in zip(y_true,y_pred):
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
    sensitivity,fpr = 0,0
    if tp+ fn !=0:

        sensitivity =   tp/(tp+ fn)
    if tn + fp !=0:
        fpr = fp/(tn + fp)
    return (sensitivity,fpr)