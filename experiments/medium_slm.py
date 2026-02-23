import numpy as np

class MediumSLM:
    """
    Medium-scale Structural Learning Model (MSLM).
    Size: 128 units.
    Implements Online Structural Learning.
    """
    def __init__(self, size=128):
        self.size = size
        # Initializing weights with slightly higher variance for larger scale
        self.W = np.random.randn(size, size) * (1.0 / np.sqrt(size))
        self.b = np.zeros(size)
        self.loss_history = []

    def predict(self, inp):
        return np.tanh(np.dot(self.W, inp) + self.b)

    def learn(self, current_state, target_next, lr=0.005, weight=1.0):
        """
        Online update rule.
        'weight' modulates the importance of this specific step (e.g., post-gap).
        """
        pred = self.predict(current_state)
        err = pred - target_next
        loss = np.mean(err**2)
        self.loss_history.append(loss)

        # Gradient Descent
        dtanh = 1 - pred**2
        grad_W = np.outer(err * dtanh, current_state)
        grad_b = err * dtanh
        
        self.W -= (lr * weight) * grad_W
        self.b -= (lr * weight) * grad_b
        return loss

    def save(self, path):
        np.save(f"{path}_W.npy", self.W)
        np.save(f"{path}_b.npy", self.b)

    def load(self, path):
        self.W = np.load(f"{path}_W.npy")
        self.b = np.load(f"{path}_b.npy")

    def run_autonomous(self, start_state, steps):
        state = start_state.copy()
        generated = []
        for _ in range(steps):
            state = self.predict(state)
            generated.append(state.copy())
        return generated
