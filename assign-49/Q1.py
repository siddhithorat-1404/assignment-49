import numpy as np


def MarvellousMean():
    Data = np.array([6, 7, 8, 9, 10, 11, 12])

    Mean = np.mean(Data)

    print("Dataset :", Data)
    print("Mean    :", Mean)


def main():
    MarvellousMean()


if __name__ == "__main__":
    main()