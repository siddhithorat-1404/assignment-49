from sklearn.metrics import classification_report


def MarvellousClassificationReport():
    Actual = [1, 1, 1, 1, 0, 0, 0, 0]

    Predicted = [1, 1, 0, 1, 0, 1, 0, 0]

    print("Actual Values    :", Actual)
    print("Predicted Values :", Predicted)

    Report = classification_report(
        Actual,
        Predicted
    )

    print("\nClassification Report:")
    print(Report)


def main():
    MarvellousClassificationReport()


if __name__ == "__main__":
    main()