"""Design of Experiments (DoE) generators for ParameterSpace."""

from __future__ import annotations

import numpy as np
from scipy.stats import qmc

from uqkit.space import ParameterSpace


def sample_mc(
    space: ParameterSpace,
    n: int,
    seed: int | None = None,
) -> np.ndarray:
    """Draw ``n`` independent Monte Carlo samples in physical space."""
    if n <= 0:
        raise ValueError("n must be positive.")
    return space.sample(n, seed=seed)


def sample_lhs(
    space: ParameterSpace,
    n: int,
    seed: int | None = None,
    scramble: bool = True,
    optimization: str | None = "random-cd",
) -> np.ndarray:
    """Draw ``n`` Latin Hypercube samples mapped to physical space."""
    if n <= 0:
        raise ValueError("n must be positive.")
    sampler = qmc.LatinHypercube(
        d=space.dim,
        scramble=scramble,
        optimization=optimization,
        seed=seed,
    )
    u = sampler.random(n=n)
    return space.from_unit(u)


def sample_sobol(
    space: ParameterSpace,
    n: int,
    seed: int | None = None,
    scramble: bool = True,
) -> np.ndarray:
    """Draw ``n`` Sobol quasi-Monte Carlo samples mapped to physical space."""
    if n <= 0:
        raise ValueError("n must be positive.")
    sampler = qmc.Sobol(d=space.dim, scramble=scramble, seed=seed)
    u = sampler.random(n=n)
    return space.from_unit(u)


def sample_saltelli(
    space: ParameterSpace,
    n: int,
    seed: int | None = None,
    calc_second_order: bool = False,
    scramble: bool = True,
) -> np.ndarray:
    """Generate a Saltelli Sobol sensitivity design in physical space.

    Returns an array of shape ``(n * (d + 2), d)`` if ``calc_second_order=False``,
    or ``(n * (2 * d + 2), d)`` if ``calc_second_order=True``, ordered as:
    ``[A, B, AB_0, ..., AB_{d-1}]`` (plus ``[BA_0, ..., BA_{d-1}]`` if second-order).
    """
    if n <= 0:
        raise ValueError("n must be positive.")
    d = space.dim
    sampler = qmc.Sobol(d=2 * d, scramble=scramble, seed=seed)
    ab = sampler.random(n=n)
    a_mat = ab[:, :d]
    b_mat = ab[:, d:]

    blocks = [a_mat, b_mat]
    for i in range(d):
        ab_i = a_mat.copy()
        ab_i[:, i] = b_mat[:, i]
        blocks.append(ab_i)

    if calc_second_order:
        for i in range(d):
            ba_i = b_mat.copy()
            ba_i[:, i] = a_mat[:, i]
            blocks.append(ba_i)

    u_all = np.vstack(blocks)
    return space.from_unit(u_all)


def sobol_indices_saltelli(
    y: np.ndarray,
    n: int,
    d: int,
    calc_second_order: bool = False,
) -> dict[str, np.ndarray]:
    """Estimate first-order (S1) and total-effect (ST) Sobol indices (Jansen/Saltelli).

    ``y`` must correspond to the row ordering of :func:`sample_saltelli`.
    """
    y = np.asarray(y, dtype=np.float64)
    expected = n * (2 * d + 2 if calc_second_order else d + 2)
    if y.shape != (expected,):
        raise ValueError(f"Expected y shape ({expected},), got {y.shape}")

    y_a = y[0:n]
    y_b = y[n : 2 * n]
    var_y = float(np.var(np.concatenate([y_a, y_b]), ddof=0))
    if var_y <= 0.0:
        return {"S1": np.zeros(d), "ST": np.zeros(d)}

    s1 = np.empty(d, dtype=np.float64)
    st = np.empty(d, dtype=np.float64)
    for i in range(d):
        y_ab_i = y[(2 + i) * n : (3 + i) * n]
        # Saltelli (2010) first-order & Jansen (1999) total-effect
        s1[i] = float(np.mean(y_b * (y_ab_i - y_a)) / var_y)
        st[i] = float(0.5 * np.mean((y_a - y_ab_i) ** 2) / var_y)
    return {"S1": s1, "ST": st}


def sample_morris(
    space: ParameterSpace,
    n_trajectories: int,
    num_levels: int = 4,
    seed: int | None = None,
) -> np.ndarray:
    """Generate a Morris elementary-effects trajectory design in physical space.

    Returns ``n_trajectories * (d + 1)`` rows where consecutive rows within each
    trajectory differ in exactly one coordinate by ``±delta``.
    """
    if n_trajectories <= 0:
        raise ValueError("n_trajectories must be positive.")
    if num_levels < 2:
        raise ValueError("num_levels must be >= 2.")

    rng = np.random.default_rng(seed)
    d = space.dim
    delta = num_levels / (2.0 * (num_levels - 1.0)) if num_levels % 2 == 0 else 1.0 / (num_levels - 1.0)
    grid = np.linspace(0.0, 1.0, num_levels)

    trajectories: list[np.ndarray] = []
    for _ in range(n_trajectories):
        # Base point on grid such that stepping +delta or -delta stays in [0, 1]
        base = np.empty(d, dtype=np.float64)
        directions = np.empty(d, dtype=np.float64)
        for j in range(d):
            valid_plus = grid[grid + delta <= 1.0 + 1e-12]
            valid_minus = grid[grid - delta >= -1e-12]
            if rng.random() < 0.5 and len(valid_plus) > 0:
                base[j] = rng.choice(valid_plus)
                directions[j] = delta
            elif len(valid_minus) > 0:
                base[j] = rng.choice(valid_minus)
                directions[j] = -delta
            else:
                base[j] = rng.choice(valid_plus)
                directions[j] = delta

        order = rng.permutation(d)
        traj = np.empty((d + 1, d), dtype=np.float64)
        traj[0] = base
        curr = base.copy()
        for step, dim_idx in enumerate(order):
            curr = curr.copy()
            curr[dim_idx] = float(np.clip(curr[dim_idx] + directions[dim_idx], 0.0, 1.0))
            traj[step + 1] = curr
        trajectories.append(traj)

    u_all = np.vstack(trajectories)
    return space.from_unit(u_all)
