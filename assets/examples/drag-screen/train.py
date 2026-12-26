"""Compare two regressors on the public DrivAerML full split. See README.md for sources."""
import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"


def table(name):
    """Index records by run ID. Do not use the ID as a feature."""
    raw = np.loadtxt(DATA / name, delimiter=",", skiprows=1)
    rows = {int(row[0]): row[1:] for row in raw}
    if len(rows) != len(raw) or not np.isfinite(raw).all():
        raise ValueError(f"Duplicate run or nonfinite value in {name}")
    return rows


def load():
    geometry = table("geo_parameters_all.csv")
    forces = table("force_mom_constref_all.csv")
    manifest = json.loads((DATA / "splits/manifest.json").read_text())
    train, valid, test = [
        [int(run.split("_")[1]) for run in manifest["full_" + split]]
        for split in ("train", "val", "test")
    ]
    ids = train + valid + test
    if (len(train), len(valid), len(test)) != (400, 34, 50) or len(set(ids)) != 484:
        raise ValueError("Expected 484 distinct cases in the full split")
    x = np.stack([geometry[i] for i in ids])
    cd = np.array([forces[i][0] for i in ids])  # Second CSV column, fixed reference area.
    x_train, x_valid, x_test = np.split(x, [len(train), len(train) + len(valid)])
    y_train, y_valid, y_test = np.split(cd, [len(train), len(train) + len(valid)])
    center, scale = x_train.mean(axis=0), x_train.std(axis=0)
    if x.shape[1] != 16 or np.any(scale == 0):
        raise ValueError("Expected 16 varying geometry parameters")
    x_train, x_valid, x_test = [(a - center) / scale for a in (x_train, x_valid, x_test)]
    return np.array(train), np.array(test), x_train, x_valid, x_test, y_train, y_valid, y_test


def distances(a, b):
    """Squared Euclidean distances between all pairs of rows."""
    return np.sum((a[:, None, :] - b[None, :, :]) ** 2, axis=2)


def kernel_ridge(d_train, d_valid, y, y_valid):
    """Select the Gaussian kernel width and penalty by validation MAE."""
    best = float("inf")
    centered = y - y.mean()
    identity = np.eye(len(y))
    for width in (2, 4, 8, 16, 32, 64):
        kernel = np.exp(-d_train / (2 * width**2))
        validation = np.exp(-d_valid / (2 * width**2))
        for penalty in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1):
            weights = np.linalg.solve(kernel + penalty * identity, centered)
            error = np.mean(np.abs(validation @ weights + y.mean() - y_valid))
            if error < best:
                best = error
                chosen = width, penalty, weights
    width, penalty, weights = chosen
    print(f"Gaussian width {width}, penalty {penalty:g}, validation MAE {best:.8f}")
    return width, weights


def main():
    train, test, x, xv, xt, y, yv, reference = load()
    width, weights = kernel_ridge(distances(x, x), distances(xv, x), y, yv)
    d_test = distances(xt, x)
    nearest = np.argsort(d_test, axis=1, kind="stable")[:, :5]
    knn = y[nearest].mean(axis=1)
    krr = np.exp(-d_test / (2 * width**2)) @ weights + y.mean()

    actual = np.lexsort((test, reference))
    for method, pred in [("5-NN", knn), ("Kernel ridge", krr)]:
        order = np.lexsort((test, pred))
        error = np.abs(pred - reference)
        best_rank = list(order).index(actual[0]) + 1
        overlap = len(set(order[:5]) & set(actual[:5]))
        print(f"{method}: MAE {error.mean():.8f}, MAPE {100 * (error / reference).mean():.4f}%, "
              f"run {test[actual[0]]} ranks {best_rank}, top-five overlap {overlap}/5")
        if not np.array_equal(order, np.lexsort((test, np.round(pred, 10)))):
            raise ValueError("CSV precision would change the prediction ranking")

    with (ROOT / "predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["run", "reference", "knn", "krr", "neighbors"])
        for i in actual:
            ids = " ".join(map(str, train[nearest[i]]))
            writer.writerow([test[i], reference[i], f"{knn[i]:.10f}", f"{krr[i]:.10f}", ids])


if __name__ == "__main__":
    main()
