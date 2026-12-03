"""Check the balanced construction and search larger raw-pair CHSH blocks."""

from itertools import product
from math import comb, hypot

import numpy as np


def reflection(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    signs = np.where(eigenvalues < -1e-11, -1, 1)
    return (eigenvectors * signs) @ eigenvectors.conj().T


def erasure_masks(n):
    order = np.arange(2**n).reshape([2] * n)
    for mask in product([False, True], repeat=n):
        survivors = [j for j, present in enumerate(mask) if present]
        missing = [j for j, present in enumerate(mask) if not present]
        permutation = order.transpose(survivors + missing).ravel()
        yield len(survivors), permutation, np.argsort(permutation)


def bob_value_and_alice_update(a0, a1, eta, masks):
    dimension = len(a0)
    slot_count = dimension.bit_length() - 1
    lifted_plus, lifted_minus = np.zeros_like(a0), np.zeros_like(a1)
    value = 0.0
    for size, permutation, reverse in masks:
        survivor_dimension = 2**size
        erased_dimension = dimension // survivor_dimension
        weight = eta**size * (1 - eta) ** (slot_count - size)
        for observable, lifted in ((a0 + a1, lifted_plus), (a0 - a1, lifted_minus)):
            reshaped = observable[np.ix_(permutation, permutation)].reshape(
                survivor_dimension, erased_dimension, survivor_dimension, erased_dimension
            )
            reduced = np.trace(reshaped, axis1=1, axis2=3)
            bob = reflection(reduced)
            value += weight * np.trace(reduced @ bob).real / dimension
            lifted_observable = np.kron(bob, np.eye(erased_dimension))
            lifted += weight * lifted_observable[np.ix_(reverse, reverse)]
    return value, reflection(lifted_plus + lifted_minus), reflection(lifted_plus - lifted_minus)


def rank_one_factor(n, eta):
    return hypot(eta**n, 1 - (1 - eta) ** n)


def rank_one_threshold(n):
    left, right = 0.5, 0.9
    for _ in range(55):
        middle = (left + right) / 2
        if rank_one_factor(n, middle) > 1:
            right = middle
        else:
            left = middle
    return (left + right) / 2


def random_alice(dimension, start, rng):
    observables = []
    for _ in range(2):
        matrix = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(
            size=(dimension, dimension)
        )
        observables.append(reflection(matrix + matrix.conj().T))
    if start % 2:
        ranks = rng.integers(1, dimension, size=2)
        for index, rank in enumerate(ranks):
            vectors = rng.normal(size=(dimension, rank)) + 1j * rng.normal(
                size=(dimension, rank)
            )
            basis = np.linalg.qr(vectors)[0]
            observables[index] = np.eye(dimension) - 2 * basis @ basis.conj().T
    return observables


def search(n, eta, starts, rng):
    masks = list(erasure_masks(n))
    best = 2.0
    for start in range(starts):
        a0, a1 = random_alice(2**n, start, rng)
        previous = -1.0
        for _ in range(60):
            value, a0, a1 = bob_value_and_alice_update(a0, a1, eta, masks)
            if value - previous < 1e-10:
                break
            previous = value
        best = max(best, value)
    return best


def check_balanced_construction():
    for n in range(2, 6):
        dimension = 2**n
        strings = np.arange(dimension)
        z_first = np.diag(1 - 2 * ((strings >> (n - 1)) & 1))
        z_second = np.diag(1 - 2 * ((strings >> (n - 2)) & 1))
        flip_all = np.eye(dimension)[::-1]
        for eta in (0.4, 0.671, 0.8, 1.0):
            norm = hypot(eta**n, 2 * eta - eta**2)
            s, c = (2 * eta - eta**2) / norm, eta**n / norm
            a0 = s * z_first + c * flip_all
            a1 = s * z_second - c * flip_all @ z_first @ z_second
            np.testing.assert_allclose(a0 @ a0, np.eye(dimension), atol=1e-12)
            np.testing.assert_allclose(a1 @ a1, np.eye(dimension), atol=1e-12)
            value, _, _ = bob_value_and_alice_update(a0, a1, eta, list(erasure_masks(n)))
            np.testing.assert_allclose(value, 2 * norm, atol=1e-12)


def check_basis_independent_bound():
    rng = np.random.default_rng(617)
    for n in range(2, 6):
        dimension = 2**n
        masks = list(erasure_masks(n))
        rank_pairs = ((1, 1), (1, dimension // 2), (2, dimension // 2))
        for ranks in rank_pairs:
            for _ in range(3):
                bases = []
                for rank in ranks:
                    shape = (dimension, rank)
                    vectors = rng.normal(size=shape) + 1j * rng.normal(size=shape)
                    bases.append(np.linalg.qr(vectors)[0])
                a0, a1 = [np.eye(dimension) - 2 * u @ u.conj().T for u in bases]
                cosines = np.linalg.svd(bases[0].conj().T @ bases[1], compute_uv=False)
                sines = np.sqrt(np.maximum(0, 1 - cosines**2))
                for eta in (0.55, 0.64, 0.8):
                    q = 1 - eta
                    cutoff = sum(
                        comb(n, lost) * eta ** (n - lost) * q**lost
                        for lost in range(n + 1)
                        if 2**lost < sum(ranks)
                    )
                    value, _, _ = bob_value_and_alice_update(a0, a1, eta, masks)
                    angle_bound = 2 + 4 / dimension * np.sum(
                        cutoff * cosines + (1 - q**n) * sines - 1
                    )
                    rank_bound = 2 + 4 * ranks[0] / dimension * (hypot(cutoff, 1 - q**n) - 1)
                    assert value <= angle_bound + 1e-12 <= rank_bound + 2e-12


def check_aligned_pair_bound():
    rng = np.random.default_rng(672)
    for n in range(2, 6):
        dimension = 2**n
        masks = list(erasure_masks(n))
        for paired_count in (1, dimension // 2):
            permutation = rng.permutation(dimension)
            a0, a1 = np.zeros((2, dimension, dimension), dtype=complex)
            distances = []
            for first, second in permutation[: 2 * paired_count].reshape(-1, 2):
                distances.append((int(first) ^ int(second)).bit_count())
                angle, phase = rng.uniform(0, np.pi / 2), rng.uniform(0, 2 * np.pi)
                diagonal = np.cos(angle) * np.diag([1.0, -1.0])
                off_diagonal = np.sin(angle) * np.array(
                    [[0, np.exp(1j * phase)], [np.exp(-1j * phase), 0]]
                )
                indices = np.ix_([first, second], [first, second])
                a0[indices] = diagonal + off_diagonal
                a1[indices] = rng.choice([-1, 1]) * (diagonal - off_diagonal)
            for singleton in permutation[2 * paired_count :]:
                a0[singleton, singleton], a1[singleton, singleton] = rng.choice([-1, 1], 2)
            for eta in (0.55, 0.64, 0.8):
                value, _, _ = bob_value_and_alice_update(a0, a1, eta, masks)
                upper = 2 + 4 / dimension * sum(rank_one_factor(k, eta) - 1 for k in distances)
                assert value <= upper + 1e-12


if __name__ == "__main__":
    check_balanced_construction()
    print("Balanced formula checked for two through five pairs.", flush=True)
    check_basis_independent_bound()
    print("Rank bound checked on seeded complex reflections for two through five pairs.", flush=True)
    check_aligned_pair_bound()
    print("Paired-product bound checked on seeded examples for two through five pairs.", flush=True)
    rng = np.random.default_rng(437)
    for n in (2, 3, 4):
        threshold = rank_one_threshold(n)
        for eta in (threshold - 0.005, 0.617, 0.64, 0.66, 0.67, 0.68):
            best = search(n, eta, 70, rng)
            rank_one = 2 + (4 / 2**n) * (rank_one_factor(n, eta) - 1)
            print(f"n={n} eta={eta:.12f} rank_one={rank_one:.10f} found={best:.10f}", flush=True)
