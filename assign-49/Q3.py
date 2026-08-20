import numpy as np
from sklearn.preprocessing import StandardScaler


def MarvellousScaler():
    Data = np.array([
        [25, 20000],
        [30, 40000],
        [35, 80000]
    ])

    print("Original Dataset:")
    print(Data)

    Scaler = StandardScaler()

    ScaledData = Scaler.fit_transform(Data)

    print("\nScaled Dataset:")
    print(ScaledData)


def main():
    MarvellousScaler()


if __name__ == "__main__":
    main()