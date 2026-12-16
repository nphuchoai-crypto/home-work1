import numpy as np
class LinearRegression:
    def __init__(self, learning_rate=0.01, epochs=5000):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.w = 0.01 # y = w * x + b
        self.b = 0.01

    def fit(self, X, y):
        """
        X: bảng dữ liệu 2 chiều gồm các hàng và cột -> mảng 
        Ví dụ:
            X = [["Vinhome", "10-20", "3", "đẹp", "75"],
                 ["Vinhome", "25-35", "2", "đẹp", "65"],
                 ["Vinhome", "25", "1", "đẹp", "45"],
                 ...
                 ]
            y = ["6 tỷ", "5 tỷ", "3 tỷ"...]

            x[0]: ["Vinhome", "10-20", "3", "đẹp", "75"] -> y: ["6 tỷ"]
        """
        n = len(X)
        for epoch in range(self.epochs):
            y_pred = self.w * X + self.b
            loss = np.mean((y - y_pred) ** 2)
            # Tính đạo hảm của loss theo w 
            l_dw = (-2 / n) * np.sum(X * (y - y_pred))
            # Tính đạo hảm của loss theo b
            l_db =(-2 / n) * np.sum(y - y_pred)

            self.w = self.w - self.learning_rate * l_dw
            self.b = self.b - self.learning_rate * l_db
            if epoch % 500 == 0:
                print(f"Epoch {epoch}: {loss:.4f}")

    def predict(self, X):
        return self.w * X + self.b
# Data:

X = np.array([3, 2, 1, 2, 3, 3], dtype=float) # Số phòng ngủ
y = np.array([6, 5, 3, 7, 6.5, 6], dtype=float) # Tỷ

model = LinearRegression()
model.fit(X, y)

print("Weight w: ", model.w)
print("Bias b: ", model.b)

X_test = np.array([2])
print("Predict: ", model.predict(X_test))