import torch
import torch.nn.functional as F
from typing import List, Tuple

def single_neuron_model(features: List[List[float]], 
                        labels: List[float], 
                        weights: List[float], 
                        bias: float) -> Tuple[List[float], float]:
    """
    Compute output probabilities and MSE for a single neuron.
    Uses built-in sigmoid and MSE loss.
    """
    # Convert inputs to tensors
    features_tensor = torch.tensor(features, dtype=torch.float32)
    labels_tensor = torch.tensor(labels, dtype=torch.float32).view(-1, 1)
    weights_tensor = torch.tensor(weights, dtype=torch.float32).view(-1, 1)
    bias_tensor = torch.tensor(bias, dtype=torch.float32)

    # Linear + activation
    linear_output = torch.matmul(features_tensor, weights_tensor) + bias_tensor
    output_tensor = torch.sigmoid(linear_output)

    # Compute MSE loss
    loss_function = torch.nn.MSELoss(reduction='mean')
    loss = loss_function(output_tensor, labels_ten