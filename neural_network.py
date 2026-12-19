#z = w1x1 + w2x2 + b
"""x1 = 2
x2 = 3

w1 = 0.5
w2 = 0.8

b = 1

z = w1*x1 + w2*x2 + b

def relu(z):
    return max(0,z)

output = relu(z)

def loss(actual, predicted):
    return (actual - predicted) ** 2

print(loss(1, 0.3))
print(loss(1, 0.9))

print(output)
print(z)"""

#Training data
training_inputs = [1, 2, 3, 4]
training_outputs = [3, 5, 7, 9]

# Initialize parameters
weight = 0.0
bias = 0.0

learning_rate = 0.01
epochs = 1000

# Training loop
for epoch in range(epochs):

    total_weight_gradient = 0
    total_bias_gradient = 0

    for x, actual in zip(training_inputs, training_outputs):
        prediction = weight * x + bias
        error = prediction - actual

        total_weight_gradient += error * x
        total_bias_gradient += error

    # Calculate average gradients
    weight_gradient = 2 * total_weight_gradient / len(training_inputs)
    bias_gradient = 2 * total_bias_gradient / len(training_inputs)

    # Update parameters
    weight -= learning_rate * weight_gradient
    bias -= learning_rate * bias_gradient

# Display what the model learned
print("Learned weight:", weight)
print("Learned bias:", bias)

print("Prediction for x = 5:", weight * 5 + bias)
