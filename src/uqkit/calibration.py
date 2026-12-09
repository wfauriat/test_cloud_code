"""Bayesian calibration: Gaussian likelihood (with surrogate variance), Laplace, MCMC, and diagnostics."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any, Literal

import numpy as np
from scipy import linalg, optimize

from uqkit.space import ParameterSpace

MCMCMethod = Literal["adaptive_mh", "ensemble"]


class GaussianLikelihood:
    """Gaussian observation likelihood incorporating optional surrogate predictive variance.

    Models ``y_obs ~ N(f_hat(theta), Sigma_obs + Sigma_surr(theta))``.
    """

    def __init__(
        self,
        y_obs: np.ndarray | Sequence[float] | float,
        obs_cov: np.ndarray | Sequence[float] | float,
    ) -> None:
        y_arr = np.asarray(y_obs, dtype=np.float64).ravel()
        if y_arr.size == 0 or not np.all(np.isfinite(y_arr)):
            raise ValueError("y_obs must be non-empty and finite.")
        self.y_obs = y_arr
        self.dim = int(y_arr.size)

        cov_arr = np.asarray(obs_cov, dtype=np.float64)
        if cov_arr.ndim == 0:
            val = float(cov_arr)
            if not np.isfinite(val) or val <= 0.0:
                raise ValueError("Scalar obs_cov must be positive and finite.")
            self._is_diag = True
            self._obs_diag = np.full(self.dim, val, dtype=np.float64)
            self._obs_cov_mat = np.diag(self._obs_diag)
        elif cov_arr.ndim == 1:
            if cov_arr.shape != (self.dim,):
                raise ValueError(f"1D obs_cov shape {cov_arr.shape} != ({self.dim},)")
            if not np.all(np.isfinite(cov_arr)) or np.any(cov_arr <= 0.0):
                raise ValueError("1D obs_cov entries must be positive and finite.")
            self._is_diag = True
            self._obs_diag = cov_arr.copy()
            self._obs_cov_mat = np.diag(self._obs_diag)
        elif cov_arr.ndim == 2:
            if cov_arr.shape != (self.dim, self.dim):
                raise ValueError(
                    f"2D obs_cov shape {cov_arr.shape} != ({self.dim}, {self.dim})"
                )
            if not np.all(np.isfinite(cov_arr)):
                raise ValueError("2D obs_cov must be finite.")
            self._is_diag = False
            self._obs_diag = np.diag(cov_arr).copy()
            self._obs_cov_mat = 0.5 * (cov_arr + cov_arr.T)
        else:
            raise ValueError(f"obs_cov must be scalar, 1D, or 2D; got ndim={cov_arr.ndim}")

    @property
    def obs_cov(self) -> np.ndarray:
        """Observation covariance matrix of shape ``(m, m)``."""
        return self._obs_cov_mat

    def log_likelihood(
        self,
        pred_mean: np.ndarray | float,
        pred_var: np.ndarray | float | None = None,
        pred_cov: np.ndarray | None = None,
    ) -> float:
        """Evaluate Gaussian log-likelihood ``log p(y_obs | theta)``."""
        mean = np.asarray(pred_mean, dtype=np.float64).ravel()
        if mean.shape != (self.dim,):
            raise ValueError(f"Expected pred_mean of length {self.dim}, got {mean.shape}")
        if not np.all(np.isfinite(mean)):
            return float("-inf")

        resid = self.y_obs - mean

        if pred_cov is None and self._is_diag:
            total_var = self._obs_diag.copy()
            if pred_var is not None:
                pv = np.asarray(pred_var, dtype=np.float64).ravel()
                if pv.size == 1 and self.dim > 1:
                    pv = np.full(self.dim, float(pv[0]), dtype=np.float64)
                if pv.shape != (self.dim,):
                    raise ValueError(f"pred_var shape {pv.shape} != ({self.dim},)")
                if not np.all(np.isfinite(pv)) or np.any(pv < 0.0):
                    return float("-inf")
                total_var = total_var + pv
            if np.any(total_var <= 0.0):
                return float("-inf")
            logdet = float(np.sum(np.log(total_var)))
            quad = float(np.sum((resid * resid) / total_var))
            return -0.5 * (self.dim * float(np.log(2.0 * np.pi)) + logdet + quad)

        cov = self._obs_cov_mat.copy()
        if pred_cov is not None:
            pc = np.asarray(pred_cov, dtype=np.float64)
            if pc.shape != (self.dim, self.dim) or not np.all(np.isfinite(pc)):
                return float("-inf")
            cov = cov + pc
        elif pred_var is not None:
            pv = np.asarray(pred_var, dtype=np.float64).ravel()
            if pv.size == 1 and self.dim > 1:
                pv = np.full(self.dim, float(pv[0]), dtype=np.float64)
            if pv.shape != (self.dim,) or not np.all(np.isfinite(pv)) or np.any(pv < 0.0):
                return float("-inf")
            cov = cov + np.diag(pv)

        cov = 0.5 * (cov + cov.T)
        try:
            chol, low = linalg.cho_factor(cov, lower=True, check_finite=False)
            logdet = 2.0 * float(np.sum(np.log(np.diag(chol))))
            alpha = linalg.cho_solve((chol, low), resid, check_finite=False)
        except linalg.LinAlgError:
            return float("-inf")
        return -0.5 * (self.dim * float(np.log(2.0 * np.pi)) + logdet + float(resid @ alpha))


class CalibrationProblem:
    """Bayesian inverse problem combining a ``ParameterSpace`` prior and ``GaussianLikelihood``."""

    def __init__(
        self,
        space: ParameterSpace,
        forward_model: Callable[[np.ndarray], Any] | Any,
        likelihood: GaussianLikelihood,
        include_surrogate_variance: bool = True,
    ) -> None:
        self.space = space
        self.forward_model = forward_model
        self.likelihood = likelihood
        self.include_surrogate_variance = include_surrogate_variance
        self._prior_specs = self._build_prior_specs(space)

    @staticmethod
    def _build_prior_specs(space: ParameterSpace) -> list[tuple[str, tuple[float, ...]]]:
        specs: list[tuple[str, tuple[float, ...]]] = []
        log_sqrt_2pi = 0.5 * float(np.log(2.0 * np.pi))
        for p in space.active_parameters:
            dp = p._dist_params
            if p.distribution == "uniform":
                lo, hi = dp["low"], dp["high"]
                specs.append(("uniform", (lo, hi, -float(np.log(hi - lo)))))
            elif p.distribution == "normal":
                mu, sd = dp["mean"], dp["std"]
                specs.append(("normal", (mu, 1.0 / sd, -log_sqrt_2pi - float(np.log(sd)))))
            elif p.distribution == "lognormal":
                mu, sg = dp["mu"], dp["sigma"]
                specs.append(("lognormal", (mu, 1.0 / sg, -log_sqrt_2pi - float(np.log(sg)))))
            else:
                lo, hi = dp["low"], dp["high"]
                mu, sd = dp["mean"], dp["std"]
                z_lo = (lo - mu) / sd
                z_hi = (hi - mu) / sd
                from scipy.special import ndtr

                log_z = float(np.log(max(ndtr(z_hi) - ndtr(z_lo), 1e-300)))
                specs.append(
                    ("truncnormal", (lo, hi, mu, 1.0 / sd, -log_sqrt_2pi - float(np.log(sd)) - log_z))
                )
        return specs

    @property
    def dim(self) -> int:
        """Number of active parameters being calibrated."""
        return self.space.dim

    @property
    def names(self) -> list[str]:
        """Names of active parameters."""
        return self.space.names

    def eval_forward(
        self,
        theta: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray | None, np.ndarray | None]:
        """Evaluate forward model/surrogate at 1D parameter vector ``theta``."""
        x = np.asarray(theta, dtype=np.float64).ravel()
        if hasattr(self.forward_model, "predict"):
            try:
                out = self.forward_model.predict(x, return_std=True)
            except TypeError:
                out = self.forward_model.predict(x)
        else:
            out = self.forward_model(x)

        if isinstance(out, tuple) and len(out) >= 2:
            mean = np.asarray(out[0], dtype=np.float64).ravel()
            if not self.include_surrogate_variance:
                return mean, None, None
            unc = np.asarray(out[1], dtype=np.float64)
            if unc.ndim == 2 and unc.shape == (mean.size, mean.size):
                return mean, None, unc
            std = unc.ravel()
            return mean, std ** 2, None

        mean = np.asarray(out, dtype=np.float64).ravel()
        return mean, None, None

    def log_prior(self, theta: np.ndarray) -> float:
        """Evaluate log-prior density at ``theta``."""
        x = np.asarray(theta, dtype=np.float64).ravel()
        total = 0.0
        for j, (dist, params) in enumerate(self._prior_specs):
            xj = float(x[j])
            if dist == "uniform":
                lo, hi, c = params
                if xj < lo or xj > hi:
                    return float("-inf")
                total += c
            elif dist == "normal":
                mu, inv_sd, c = params
                z = (xj - mu) * inv_sd
                total += c - 0.5 * z * z
            elif dist == "lognormal":
                mu, inv_sg, c = params
                if xj <= 0.0:
                    return float("-inf")
                lx = float(np.log(xj))
                z = (lx - mu) * inv_sg
                total += c - lx - 0.5 * z * z
            else:
                lo, hi, mu, inv_sd, c = params
                if xj < lo or xj > hi:
                    return float("-inf")
                z = (xj - mu) * inv_sd
                total += c - 0.5 * z * z
        return total if np.isfinite(total) else float("-inf")

    def log_likelihood(self, theta: np.ndarray) -> float:
        """Evaluate Gaussian log-likelihood at ``theta``."""
        mean, pred_var, pred_cov = self.eval_forward(theta)
        return self.likelihood.log_likelihood(mean, pred_var=pred_var, pred_cov=pred_cov)

    def log_posterior(self, theta: np.ndarray) -> float:
        """Evaluate unnormalized log-posterior ``log p(theta) + log p(y_obs | theta)``."""
        lp = self.log_prior(theta)
        if not np.isfinite(lp):
            return float("-inf")
        ll = self.log_likelihood(theta)
        if not np.isfinite(ll):
            return float("-inf")
        return lp + ll

    def neg_log_posterior(self, theta: np.ndarray) -> float:
        """Negative log-posterior for minimization (returns ``1e30`` outside support)."""
        val = self.log_posterior(theta)
        return -val if np.isfinite(val) else 1e30


@dataclass
class LaplaceResult:
    """Result of Laplace (Gaussian) posterior approximation around the MAP estimate."""

    names: list[str]
    mean: np.ndarray
    cov: np.ndarray
    std: np.ndarray
    samples: np.ndarray
    map_log_posterior: float
    hessian: np.ndarray
    n_starts: int


@dataclass
class DiagnosticsResult:
    """MCMC convergence diagnostics: split-Rhat, ESS, and acceptance rate."""

    r_hat: np.ndarray
    ess: np.ndarray
    acceptance_rate: float
    n_chains: int
    n_samples_per_chain: int


@dataclass
class MCMCResult:
    """Result of MCMC posterior sampling."""

    names: list[str]
    chains: np.ndarray
    samples: np.ndarray
    log_posterior: np.ndarray
    acceptance_rate: float
    per_chain_acceptance: np.ndarray
    diagnostics: DiagnosticsResult
    mean: np.ndarray
    std: np.ndarray
    cov: np.ndarray


@dataclass
class PosteriorSummary:
    """Summary statistics and credible intervals for posterior samples."""

    names: list[str]
    mean: np.ndarray
    std: np.ndarray
    median: np.ndarray
    cov: np.ndarray
    credible_intervals: dict[float, tuple[np.ndarray, np.ndarray]]


@dataclass
class CoverageResult:
    """Empirical credible-interval coverage check against a true parameter vector."""

    level: float
    covered: np.ndarray
    all_covered: bool
    low: np.ndarray
    high: np.ndarray


def _scipy_bounds(space: ParameterSpace) -> list[tuple[float | None, float | None]]:
    out: list[tuple[float | None, float | None]] = []
    for p in space.active_parameters:
        lo, hi = p.bounds
        out.append((lo if np.isfinite(lo) else None, hi if np.isfinite(hi) else None))
    return out


def _finite_diff_hessian(
    fn: Callable[[np.ndarray], float],
    x0: np.ndarray,
    bounds: list[tuple[float | None, float | None]],
    rel_step: float = 1e-5,
) -> np.ndarray:
    """Central finite-difference Hessian of ``fn`` at ``x0`` respecting parameter bounds."""
    d = x0.size
    steps = rel_step * np.maximum(1.0, np.abs(x0))
    for i, (lo, hi) in enumerate(bounds):
        if lo is not None:
            steps[i] = min(steps[i], 0.4 * max(x0[i] - lo, 1e-12))
        if hi is not None:
            steps[i] = min(steps[i], 0.4 * max(hi - x0[i], 1e-12))
        steps[i] = max(steps[i], 1e-9)

    f0 = fn(x0)
    hess = np.zeros((d, d), dtype=np.float64)

    for i in range(d):
        ei = np.zeros(d, dtype=np.float64)
        ei[i] = steps[i]
        fp = fn(x0 + ei)
        fm = fn(x0 - ei)
        hess[i, i] = (fp - 2.0 * f0 + fm) / (steps[i] ** 2)

        for j in range(i + 1, d):
            ej = np.zeros(d, dtype=np.float64)
            ej[j] = steps[j]
            fpp = fn(x0 + ei + ej)
            fpm = fn(x0 + ei - ej)
            fmp = fn(x0 - ei + ej)
            fmm = fn(x0 - ei - ej)
            val = (fpp - fpm - fmp + fmm) / (4.0 * steps[i] * steps[j])
            hess[i, j] = val
            hess[j, i] = val

    return 0.5 * (hess + hess.T)


def laplace_posterior(
    problem: CalibrationProblem,
    n_starts: int = 5,
    seed: int | None = 42,
    n_samples: int = 2000,
    method: str = "L-BFGS-B",
    hess_step: float = 1e-5,
) -> LaplaceResult:
    """Compute Laplace Gaussian approximation around the MAP estimate.

    Finds the MAP estimate via multi-start ``scipy.optimize.minimize``, computes
    the numerical Hessian of the negative log-posterior at the MAP, and inverts
    it to obtain the posterior covariance matrix.
    """
    if n_starts < 1:
        raise ValueError("n_starts must be >= 1.")
    if n_samples < 0:
        raise ValueError("n_samples must be non-negative.")

    rng = np.random.default_rng(seed)
    d = problem.dim
    bounds = _scipy_bounds(problem.space)

    starts: list[np.ndarray] = [
        np.array([float(p.default) for p in problem.space.active_parameters], dtype=np.float64)
    ]
    if n_starts > 1:
        extra = problem.space.sample(n_starts - 1, seed=rng)
        for row in extra:
            starts.append(row)

    best_x = starts[0]
    best_val = float("inf")

    for x0 in starts:
        res = optimize.minimize(
            problem.neg_log_posterior,
            x0,
            method=method,
            bounds=bounds,
        )
        if np.isfinite(res.fun) and res.fun < best_val:
            best_val = float(res.fun)
            best_x = np.asarray(res.x, dtype=np.float64).copy()

    if not np.isfinite(best_val):
        raise RuntimeError("MAP optimization failed to find a finite log-posterior point.")

    hess = _finite_diff_hessian(problem.neg_log_posterior, best_x, bounds, rel_step=hess_step)
    eigvals, eigvecs = linalg.eigh(hess)
    min_eig = 1e-10 * max(float(np.max(eigvals)), 1.0)
    eigvals_spd = np.maximum(eigvals, min_eig)
    cov = (eigvecs / eigvals_spd[None, :]) @ eigvecs.T
    cov = 0.5 * (cov + cov.T)
    std = np.sqrt(np.maximum(np.diag(cov), 0.0))

    if n_samples > 0:
        samples = rng.multivariate_normal(best_x, cov, size=n_samples)
    else:
        samples = np.empty((0, d), dtype=np.float64)

    return LaplaceResult(
        names=problem.names,
        mean=best_x,
        cov=cov,
        std=std,
        samples=samples,
        map_log_posterior=-best_val,
        hessian=hess,
        n_starts=n_starts,
    )


def _autocorr_fft(x: np.ndarray) -> np.ndarray:
    """Compute normalized autocorrelation of a 1D chain via FFT."""
    n = x.shape[0]
    if n < 2:
        return np.ones(1, dtype=np.float64)
    xc = x - np.mean(x)
    var = float(np.dot(xc, xc)) / n
    if var <= 1e-30:
        return np.ones(n, dtype=np.float64)
    nfft = 1 << (2 * n - 1).bit_length()
    fft = np.fft.rfft(xc, n=nfft)
    acf = np.fft.irfft(fft * np.conjugate(fft), n=nfft)[:n]
    acf /= np.arange(n, 0, -1, dtype=np.float64)
    acf /= acf[0]
    return acf


def compute_diagnostics(
    chains: np.ndarray,
    acceptance_rate: float = 0.0,
) -> DiagnosticsResult:
    """Compute split-``R_hat`` (Gelman-Rubin) and ESS from ``chains`` of shape ``(m, n, d)``."""
    arr = np.asarray(chains, dtype=np.float64)
    if arr.ndim != 3:
        raise ValueError(f"Expected chains of shape (n_chains, n_samples, d), got {arr.shape}")
    m, n, d = arr.shape
    if n < 4:
        return DiagnosticsResult(
            r_hat=np.full(d, np.nan, dtype=np.float64),
            ess=np.full(d, float(m * n), dtype=np.float64),
            acceptance_rate=float(acceptance_rate),
            n_chains=m,
            n_samples_per_chain=n,
        )

    half = n // 2
    split = np.concatenate([arr[:, :half, :], arr[:, half : 2 * half, :]], axis=0)
    m2 = split.shape[0]

    r_hat = np.empty(d, dtype=np.float64)
    ess = np.empty(d, dtype=np.float64)

    for j in range(d):
        s_j = split[:, :, j]
        chain_means = np.mean(s_j, axis=1)
        overall_mean = float(np.mean(chain_means))
        b_var = (half / max(m2 - 1, 1)) * float(np.sum((chain_means - overall_mean) ** 2))
        w_var = float(np.mean(np.var(s_j, axis=1, ddof=1)))
        if w_var <= 1e-30:
            r_hat[j] = 1.0 if b_var <= 1e-30 else float("inf")
            ess[j] = float(m2 * half)
            continue

        var_plus = ((half - 1.0) / half) * w_var + (1.0 / half) * b_var
        r_hat[j] = float(np.sqrt(var_plus / w_var))

        # Mean autocorrelation across split chains + Geyer's initial positive sequence
        acf_mean = np.mean([_autocorr_fft(s_j[c]) for c in range(m2)], axis=0)
        tau = 1.0
        for k in range(1, half - 1, 2):
            pair_sum = float(acf_mean[k] + acf_mean[k + 1])
            if pair_sum <= 0.0:
                break
            tau += 2.0 * pair_sum
        tau = max(tau, 1.0)
        ess[j] = float((m2 * half) / tau)

    return DiagnosticsResult(
        r_hat=r_hat,
        ess=ess,
        acceptance_rate=float(acceptance_rate),
        n_chains=m,
        n_samples_per_chain=n,
    )


def _run_adaptive_mh(
    problem: CalibrationProblem,
    init_positions: np.ndarray,
    init_cov: np.ndarray,
    n_samples: int,
    burn_in: int,
    thin: int,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Run independent Adaptive Metropolis-Hastings chains (Haario et al. 2001)."""
    n_chains, d = init_positions.shape
    total_steps = burn_in + n_samples * thin
    kept_chains = np.empty((n_chains, n_samples, d), dtype=np.float64)
    kept_lp = np.empty((n_chains, n_samples), dtype=np.float64)
    acc_rates = np.empty(n_chains, dtype=np.float64)

    scale = (2.38 ** 2) / max(d, 1)
    eps_eye = 1e-10 * np.eye(d)

    for c in range(n_chains):
        theta = init_positions[c].copy()
        lp = problem.log_posterior(theta)
        if not np.isfinite(lp):
            raise RuntimeError(f"Chain {c} initial position has non-finite log-posterior.")

        mean_est = theta.copy()
        cov_est = init_cov.copy()
        prop_chol = linalg.cholesky(scale * (cov_est + eps_eye), lower=True)

        accepted = 0
        kept_idx = 0
        adapt_start = max(20, 2 * d)

        for step in range(total_steps):
            prop = theta + prop_chol @ rng.standard_normal(d)
            lp_prop = problem.log_posterior(prop)
            if np.isfinite(lp_prop) and np.log(rng.random()) < (lp_prop - lp):
                theta = prop
                lp = lp_prop
                accepted += 1

            # Adapt proposal covariance only during burn-in to preserve stationarity
            if step < burn_in:
                t = step + 1
                delta = theta - mean_est
                mean_est = mean_est + delta / (t + 1)
                cov_est = ((t - 1) / t) * cov_est + (1.0 / (t + 1)) * np.outer(delta, delta)
                if t >= adapt_start and t % 10 == 0:
                    try:
                        prop_chol = linalg.cholesky(scale * (cov_est + eps_eye), lower=True)
                    except linalg.LinAlgError:
                        pass
            elif (step - burn_in) % thin == 0 and kept_idx < n_samples:
                kept_chains[c, kept_idx] = theta
                kept_lp[c, kept_idx] = lp
                kept_idx += 1

        acc_rates[c] = accepted / max(total_steps, 1)

    return kept_chains, kept_lp, acc_rates


def _run_goodman_weare(
    problem: CalibrationProblem,
    init_positions: np.ndarray,
    n_samples: int,
    burn_in: int,
    thin: int,
    rng: np.random.Generator,
    stretch_a: float = 2.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Run Goodman-Weare (2010) affine-invariant stretch-move ensemble sampler."""
    n_walkers, d = init_positions.shape
    if n_walkers < 4 or n_walkers % 2 != 0:
        raise ValueError("Ensemble sampler requires an even number of walkers >= 4.")

    walkers = init_positions.copy()
    lps = np.array([problem.log_posterior(w) for w in walkers], dtype=np.float64)
    if not np.all(np.isfinite(lps)):
        raise RuntimeError("Some ensemble walkers have non-finite initial log-posterior.")

    total_steps = burn_in + n_samples * thin
    kept_chains = np.empty((n_walkers, n_samples, d), dtype=np.float64)
    kept_lp = np.empty((n_walkers, n_samples), dtype=np.float64)
    accepted = np.zeros(n_walkers, dtype=np.int64)

    half = n_walkers // 2
    idx_a = np.arange(0, half)
    idx_b = np.arange(half, n_walkers)
    kept_idx = 0

    for step in range(total_steps):
        for active_idx, comp_idx in ((idx_a, idx_b), (idx_b, idx_a)):
            partners = rng.choice(comp_idx, size=half, replace=True)
            u = rng.random(half)
            z = ((stretch_a - 1.0) * u + 1.0) ** 2 / stretch_a
            props = walkers[partners] + z[:, None] * (walkers[active_idx] - walkers[partners])

            for k, w_idx in enumerate(active_idx):
                lp_prop = problem.log_posterior(props[k])
                if np.isfinite(lp_prop):
                    log_acc = (d - 1.0) * np.log(z[k]) + (lp_prop - lps[w_idx])
                    if np.log(rng.random()) < log_acc:
                        walkers[w_idx] = props[k]
                        lps[w_idx] = lp_prop
                        accepted[w_idx] += 1

        if step >= burn_in and (step - burn_in) % thin == 0 and kept_idx < n_samples:
            kept_chains[:, kept_idx, :] = walkers
            kept_lp[:, kept_idx] = lps
            kept_idx += 1

    acc_rates = accepted / max(total_steps, 1)
    return kept_chains, kept_lp, acc_rates


def mcmc_posterior(
    problem: CalibrationProblem,
    n_samples: int = 2000,
    n_chains: int = 4,
    burn_in: int = 500,
    thin: int = 1,
    method: MCMCMethod = "adaptive_mh",
    seed: int | None = 42,
    init_scale: float = 0.25,
    initial_positions: np.ndarray | None = None,
) -> MCMCResult:
    """Sample the Bayesian posterior using Adaptive Metropolis-Hastings or Goodman-Weare ensemble.

    Parameters
    ----------
    problem : CalibrationProblem
    n_samples : int
        Number of kept (post-burn-in, thinned) samples per chain.
    n_chains : int
        Number of independent chains (or walkers for ``method="ensemble"``).
    burn_in : int
        Number of initial steps discarded per chain.
    thin : int
        Keep every ``thin``-th sample after burn-in.
    method : {"adaptive_mh", "ensemble"}
        Sampling algorithm.
    seed : int or None
        Random seed for deterministic reproducibility.
    """
    if method not in ("adaptive_mh", "ensemble"):
        raise ValueError(f"Unsupported MCMC method: {method!r}")
    if n_samples < 1 or n_chains < 2 or burn_in < 0 or thin < 1:
        raise ValueError("Invalid MCMC chain/sample/burn-in/thin configuration.")

    rng = np.random.default_rng(seed)
    d = problem.dim

    if method == "ensemble":
        n_chains = max(n_chains, 2 * d + 2)
        if n_chains % 2 == 1:
            n_chains += 1

    init_cov = np.eye(d, dtype=np.float64) * 0.05
    if initial_positions is None:
        try:
            lap = laplace_posterior(problem, n_starts=3, seed=seed, n_samples=0)
            center = lap.mean
            init_cov = lap.cov
            chol = linalg.cholesky(init_cov + 1e-10 * np.eye(d), lower=True)
            pos = np.empty((n_chains, d), dtype=np.float64)
            for c in range(n_chains):
                for _ in range(50):
                    cand = center + init_scale * (chol @ rng.standard_normal(d))
                    if np.isfinite(problem.log_posterior(cand)):
                        pos[c] = cand
                        break
                else:
                    pos[c] = center
        except Exception:  # noqa: BLE001
            pos = problem.space.sample(n_chains, seed=rng)
    else:
        pos = np.asarray(initial_positions, dtype=np.float64)
        if pos.shape != (n_chains, d):
            raise ValueError(f"initial_positions shape {pos.shape} != ({n_chains}, {d})")

    if method == "adaptive_mh":
        chains, lps, acc_rates = _run_adaptive_mh(
            problem=problem,
            init_positions=pos,
            init_cov=init_cov,
            n_samples=n_samples,
            burn_in=burn_in,
            thin=thin,
            rng=rng,
        )
    else:
        chains, lps, acc_rates = _run_goodman_weare(
            problem=problem,
            init_positions=pos,
            n_samples=n_samples,
            burn_in=burn_in,
            thin=thin,
            rng=rng,
        )

    flat = chains.reshape(-1, d)
    acc_mean = float(np.mean(acc_rates))
    diag = compute_diagnostics(chains, acceptance_rate=acc_mean)
    mean = np.mean(flat, axis=0)
    std = np.std(flat, axis=0, ddof=1)
    cov = np.cov(flat, rowvar=False, ddof=1) if d > 1 else np.array([[float(std[0] ** 2)]])

    return MCMCResult(
        names=problem.names,
        chains=chains,
        samples=flat,
        log_posterior=lps,
        acceptance_rate=acc_mean,
        per_chain_acceptance=acc_rates,
        diagnostics=diag,
        mean=mean,
        std=std,
        cov=cov,
    )


def summarize_posterior(
    samples: np.ndarray,
    names: Sequence[str] | None = None,
    ci_levels: Sequence[float] = (0.90, 0.95),
) -> PosteriorSummary:
    """Compute posterior mean, std, median, covariance, and credible intervals."""
    arr = np.asarray(samples, dtype=np.float64)
    if arr.ndim == 1:
        arr = arr[:, None]
    if arr.ndim != 2 or arr.shape[0] < 2:
        raise ValueError("samples must be a 2D array with at least 2 rows.")
    d = arr.shape[1]
    param_names = list(names) if names is not None else [f"theta_{i}" for i in range(d)]

    mean = np.mean(arr, axis=0)
    std = np.std(arr, axis=0, ddof=1)
    median = np.median(arr, axis=0)
    cov = np.cov(arr, rowvar=False, ddof=1) if d > 1 else np.array([[float(std[0] ** 2)]])

    cis: dict[float, tuple[np.ndarray, np.ndarray]] = {}
    for lvl in ci_levels:
        if not (0.0 < lvl < 1.0):
            raise ValueError(f"Credible interval level must be in (0, 1), got {lvl}")
        alpha = 1.0 - lvl
        lo = np.percentile(arr, 100.0 * (0.5 * alpha), axis=0)
        hi = np.percentile(arr, 100.0 * (1.0 - 0.5 * alpha), axis=0)
        cis[float(lvl)] = (lo, hi)

    return PosteriorSummary(
        names=param_names,
        mean=mean,
        std=std,
        median=median,
        cov=cov,
        credible_intervals=cis,
    )


def check_empirical_coverage(
    samples: np.ndarray,
    theta_true: np.ndarray | Sequence[float],
    level: float = 0.95,
) -> CoverageResult:
    """Check whether ``theta_true`` falls within the ``level`` posterior credible intervals."""
    arr = np.asarray(samples, dtype=np.float64)
    if arr.ndim == 1:
        arr = arr[:, None]
    true_vec = np.asarray(theta_true, dtype=np.float64).ravel()
    if true_vec.shape != (arr.shape[1],):
        raise ValueError(
            f"theta_true shape {true_vec.shape} != ({arr.shape[1]},)"
        )
    summary = summarize_posterior(arr, ci_levels=(level,))
    lo, hi = summary.credible_intervals[float(level)]
    covered = (true_vec >= lo) & (true_vec <= hi)
    return CoverageResult(
        level=float(level),
        covered=covered,
        all_covered=bool(np.all(covered)),
        low=lo,
        high=hi,
    )
