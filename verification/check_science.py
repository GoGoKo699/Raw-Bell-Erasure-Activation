import itertools
import json

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def reduce(operator, mask):
    qubits = len(mask)
    tensor = operator.reshape((2,) * (2 * qubits))
    remaining = qubits
    for index in reversed(range(qubits)):
        if not mask[index]:
            tensor = np.trace(tensor, axis1=index, axis2=index + remaining)
            remaining -= 1
    return tensor.reshape((2**remaining, 2**remaining))


def chsh(first, second, survival, copies):
    value = 0.0
    for mask in itertools.product((False, True), repeat=copies):
        kept = sum(mask)
        probability = survival**kept * (1 - survival)**(copies - kept)
        norms = sum(
            abs(np.linalg.eigvalsh(reduce(operator, mask))).sum()
            for operator in (first + second, first - second)
        )
        value += probability * norms / 2**copies
    return value


def reflections(copies, survival):
    coherence = survival**copies
    nonempty = 1 - (1 - survival)**copies
    angle = np.arctan2(coherence, nonempty) / 2
    first = np.zeros(2**copies)
    second = first.copy()
    first[[0, -1]] = np.cos(angle), np.sin(angle)
    second[[0, -1]] = np.sin(angle), np.cos(angle)
    return tuple(np.eye(2**copies) - 2 * np.outer(v, v) for v in (first, second))


def random_reflection(rng, rank):
    matrix = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    basis = np.linalg.qr(matrix)[0][:, :rank]
    return np.eye(4) - 2 * basis @ basis.conj().T


def verify():
    rng = np.random.default_rng(8615)
    samples = 0
    for eta in np.linspace(0, 1, 51):
        scale = np.hypot(eta, 2 - eta)
        s, a = (2 - eta) / scale, eta / scale
        f = eta * scale
        balanced_first = s * np.kron(Z, I) + a * np.kron(X, X)
        balanced_second = s * np.kron(I, Z) + a * np.kron(Y, Y)
        assert np.isclose(chsh(balanced_first, balanced_second, eta, 2), 2 * f)

        product = np.array([1, 0, 1, 0]) / np.sqrt(2)
        mixed_first = np.eye(4) - 2 * np.outer(product, product)
        mixed_second = np.kron(Z, I)
        mixed = 1 + np.sqrt(2) * eta**2 + (np.sqrt(5) - 1) * eta * (1 - eta)
        assert np.isclose(chsh(mixed_first, mixed_second, eta, 2), mixed)

        for copies in range(1, 7):
            first, second = reflections(copies, eta)
            norm = np.hypot(eta**copies, 1 - (1 - eta)**copies)
            expected = 2 + 4 / 2**copies * (norm - 1)
            assert np.isclose(chsh(first, second, eta, copies), expected)

        for ranks, bound in [((1, 1), 1 + f), ((2, 2), 2 * f), ((1, 2), mixed)]:
            for _ in range(25):
                first, second = (random_reflection(rng, rank) for rank in ranks)
                assert chsh(first, second, eta, 2) <= bound + 1e-10
                samples += 1

    lower, upper = 0.0, 1.0
    for _ in range(60):
        eta = (lower + upper) / 2
        if eta * np.hypot(eta, 2 - eta) > 1:
            upper = eta
        else:
            lower = eta
    print(json.dumps({
        "survival_grid_points": 51,
        "rank_one_examples": 51 * 6,
        "arbitrary_rank_random_checks": samples,
        "two_copy_threshold": (lower + upper) / 2,
        "one_copy_threshold": 1 / np.sqrt(2),
        "rank_one_infimum": (np.sqrt(5) - 1) / 2,
        "two_copy_example_at_0_69": 2 * 0.69 * np.hypot(0.69, 1.31),
    }))


if __name__ == "__main__":
    verify()
