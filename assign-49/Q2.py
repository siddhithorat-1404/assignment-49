import numpy as np


def MarvellousStatistics():
    Data = np.array([6, 7, 8, 9, 10, 11, 12])

    Variance = np.var(Data)
    StandardDeviation = np.std(Data)

    print("Dataset            :", Data)
    print("Variance           :", Variance)
    print("Standard Deviation :", StandardDeviation)


def main():
    MarvellousStatistics()


if __name__ == "__main__":
    main()