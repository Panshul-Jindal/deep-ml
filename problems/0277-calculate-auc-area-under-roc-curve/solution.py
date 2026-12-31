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


def compute_roc_curve(y_true: list, y_scores: list) -> tuple:
    """
    Compute ROC curve points (FPR, TPR) for binary classification.
    
    Args:
        y_true: Binary ground truth labels (0 or 1)
        y_scores: Predicted scores/probabilities for the positive class
    
    Returns:
        Tuple of (fpr, tpr) where each is a list of floats
    """
    FPRs = []
    TPRs =[]
    thresholds = list(set(y_scores))
    thresholds.append(2.0)

    thresholds.sort(reverse=True)
    for threshold in thresholds:
        y_pred = []
        for y_score in y_scores:
            if y_score >= threshold:
                y_pred.append(1)
            else:
                y_pred.append(0)
        tpr,fpr = compute_tpr_fpr(y_true, y_pred)
        TPRs.append(tpr)
        FPRs.append(fpr)
    return (FPRs,TPRs)





def calculate_auc(y_true, y_scores):
    """
    Calculate the Area Under the ROC Curve (AUC).
    
    Args:
        y_true: List or array of binary ground truth labels (0 or 1)
        y_scores: List or array of predicted probabilities or confidence scores
        
    Returns:
        AUC value as a float
    """
    # Your code here
    FPRs,TPRs = compute_roc_curve(y_true,y_scores)

    N = len(FPRs)
    area =0 
    for i in range(N-1):
        x1,x2 = FPRs[i],FPRs[i+1]
        y1,y2 = TPRs[i],TPRs[i+1]
        area += 1.0/2 * (y1+y2) * (x2-x1)
    return area




