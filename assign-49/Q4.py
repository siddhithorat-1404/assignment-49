import numpy as np
from sklearn.preprocessing import StandardScaler


def MarvellousDistance():
    Data = np.array([
        [25, 20000],
        [30, 40000],
        [35, 80000]
    ])

    # Select two points

    Point1 = Data[0]
    Point2 = Data[1]

    print("Point 1 :", Point1)
    print("Point 2 :", Point2)

    # Calculate distance before scaling

    DistanceBefore = np.linalg.norm(Point1 - Point2)

    print("\nEuclidean Distance Before Scaling :",
          DistanceBefore)

    # Create StandardScaler object

    Scaler = StandardScaler()

    # Apply feature scaling

    ScaledData = Scaler.fit_transform(Data)

    print("\nScaled Dataset:")
    print(ScaledData)

    # Select scaled points

    ScaledPoint1 = ScaledData[0]
    ScaledPoint2 = ScaledData[1]

    # Calculate distance after scaling

    DistanceAfter = np.linalg.norm(
        ScaledPoint1 - ScaledPoint2
    )

    print("\nEuclidean Distance After Scaling  :",
          DistanceAfter)


def main():
    MarvellousDistance()


if __name__ == "__main__":
    main()