"""Owned anisotropic Gaussian Process regressor with Cholesky LML optimization."""

from __future__ import annotations

from typing import Literal

import numpy as np
from scipy import linalg, optimize

KernelName = Literal["matern52", "matern32", "rbf"]
MeanName = Literal["zero", "constant", "linear"]


class GaussianProcessSurrogate:
    """Anisotropic ARD Gaussian Process regressor.

    Supports Matérn 5/2, Matérn 3/2, and RBF kernels, optional zero/constant/linear
    trend (universal kriging), nugget/noise variance, and multi-start L-BFGS-B
    hyperparameter optimization of the Cholesky log-marginal likelihood.
    """

    def __init__(
        self,
        kernel: KernelName = "matern52",
        mean: MeanName = "constant",
        noise_variance: float = 1e-8,
        optimize_noise: bool = False,
        n_restarts: int = 3,
        seed: int | None = 42,
    ) -> None:
        if kernel not in ("matern52", "matern32", "rbf"):
            raise ValueError(f"Unsupported kernel: {kernel!r}")
        if mean not in ("zero", "constant", "linear"):
            raise ValueError(f"Unsupported mean function: {mean!r}")
        if noise_variance < 0.0:
            raise ValueError("noise_variance must be non-negative.")

        self.kernel: KernelName = kernel
        self.mean: MeanName = mean
        self.noise_variance = float(noise_variance)
        self.optimize_noise = optimize_noise
        self.n_restarts = max(1, int(n_restarts))
        self.seed = seed

        self._x_min: np.ndarray | None = None
        self._x_span: np.ndarray | None = None
        self._x_train: np.ndarray | None = None
        self._y_mean: float = 0.0
        self._y_std: float = 1.0
        self._y_train: np.ndarray | None = None

        self.signal_variance_: float = 1.0
        self.lengthscales_: np.ndarray | None = None
        self.noise_variance_: float = float(noise_variance)
        self.log_marginal_likelihood_: float = float("-inf")

        self._chol: np.ndarray | None = None
        self._alpha: np.ndarray | None = None
        self._beta: np.ndarray | None = None
        self._h_train: np.ndarray | None = None
        self._ht_kinv_h_inv: np.ndarray | None = None
        self._kinv_h: np.ndarray | None = None

    def _design_matrix(self, x_scaled: np.ndarray) -> np.ndarray:
        n = x_scaled.shape[0]
        if self.mean == "zero":
            return np.empty((n, 0), dtype=np.float64)
        if self.mean == "constant":
            return np.ones((n, 1), dtype=np.float64)
        return np.hstack([np.ones((n, 1), dtype=np.float64), x_scaled])

    def _kernel_and_grads(
        self,
        x1: np.ndarray,
        x2: np.ndarray,
        sf2: float,
        lengthscales: np.ndarray,
        compute_grads: bool = False,
    ) -> tuple[np.ndarray, list[np.ndarray] | None]:
        diff = (x1[:, None, :] - x2[None, :, :]) / lengthscales[None, None, :]
        d2_comp = diff * diff
        d2 = np.sum(d2_comp, axis=2)

        if self.kernel == "rbf":
            k_mat = sf2 * np.exp(-0.5 * d2)
            if not compute_grads:
                return k_mat, None
            grads = [k_mat]
            for j in range(x1.shape[1]):
                grads.append(k_mat * d2_comp[:, :, j])
            return k_mat, grads

        r = np.sqrt(np.maximum(d2, 0.0))
        if self.kernel == "matern32":
            s3r = np.sqrt(3.0) * r
            exp_term = np.exp(-s3r)
            k_mat = sf2 * (1.0 + s3r) * exp_term
            if not compute_grads:
                return k_mat, None
            grads = [k_mat]
            factor = 3.0 * sf2 * exp_term
            for j in range(x1.shape[1]):
                grads.append(factor * d2_comp[:, :, j])
            return k_mat, grads

        # matern52
        s5r = np.sqrt(5.0) * r
        exp_term = np.exp(-s5r)
        k_mat = sf2 * (1.0 + s5r + (5.0 / 3.0) * d2) * exp_term
        if not compute_grads:
            return k_mat, None
        grads = [k_mat]
        factor = (5.0 / 3.0) * sf2 * (1.0 + s5r) * exp_term
        for j in range(x1.shape[1]):
            grads.append(factor * d2_comp[:, :, j])
        return k_mat, grads

    def _nlml_and_grad(
        self,
        theta: np.ndarray,
        x_scaled: np.ndarray,
        y_scaled: np.ndarray,
        h_mat: np.ndarray,
    ) -> tuple[float, np.ndarray]:
        d = x_scaled.shape[1]
        sf2 = float(np.exp(theta[0]))
        ls = np.exp(theta[1 : 1 + d])
        noise = float(np.exp(theta[1 + d])) if self.optimize_noise else self.noise_variance_

        n = x_scaled.shape[0]
        k_mat, k_grads = self._kernel_and_grads(x_scaled, x_scaled, sf2, ls, compute_grads=True)
        assert k_grads is not None
        k_noisy = k_mat + (noise + 1e-10) * np.eye(n)

        try:
            chol = linalg.cholesky(k_noisy, lower=True)
        except linalg.LinAlgError:
            return 1e12, np.zeros_like(theta)

        if h_mat.shape[1] > 0:
            kinv_h = linalg.cho_solve((chol, True), h_mat)
            ht_kinv_h = h_mat.T @ kinv_h + 1e-10 * np.eye(h_mat.shape[1])
            beta = linalg.solve(ht_kinv_h, kinv_h.T @ y_scaled, assume_a="pos")
            resid = y_scaled - h_mat @ beta
        else:
            resid = y_scaled

        alpha = linalg.cho_solve((chol, True), resid)
        logdet = 2.0 * float(np.sum(np.log(np.diag(chol))))
        nlml = 0.5 * (float(resid @ alpha) + logdet + n * np.log(2.0 * np.pi))

        kinv = linalg.cho_solve((chol, True), np.eye(n))
        q_mat = kinv - np.outer(alpha, alpha)

        grad = np.empty_like(theta)
        for m in range(1 + d):
            grad[m] = 0.5 * float(np.sum(q_mat * k_grads[m]))
        if self.optimize_noise:
            grad[1 + d] = 0.5 * noise * float(np.trace(q_mat))
        return nlml, grad

    def fit(self, x: np.ndarray, y: np.ndarray) -> GaussianProcessSurrogate:
        """Fit GP hyperparameters and Cholesky factors on training data ``(x, y)``."""
        x_arr = np.asarray(x, dtype=np.float64)
        y_arr = np.asarray(y, dtype=np.float64).ravel()
        if x_arr.ndim != 2:
            raise ValueError(f"Expected 2D x array, got shape {x_arr.shape}")
        if x_arr.shape[0] != y_arr.shape[0]:
            raise ValueError("x and y must have the same number of samples.")
        if x_arr.shape[0] < 2:
            raise ValueError("At least 2 samples are required to fit a GP.")

        self._x_min = np.min(x_arr, axis=0)
        span = np.max(x_arr, axis=0) - self._x_min
        self._x_span = np.where(span > 0.0, span, 1.0)
        x_scaled = (x_arr - self._x_min) / self._x_span

        self._y_mean = float(np.mean(y_arr))
        y_std = float(np.std(y_arr))
        self._y_std = y_std if y_std > 1e-14 else 1.0
        y_scaled = (y_arr - self._y_mean) / self._y_std

        self._x_train = x_scaled
        self._y_train = y_scaled
        h_mat = self._design_matrix(x_scaled)
        self._h_train = h_mat

        # Scale noise variance to normalized y space
        self.noise_variance_ = self.noise_variance / (self._y_std ** 2)

        d = x_scaled.shape[1]
        bounds = [(np.log(1e-4), np.log(1e3))] + [(np.log(1e-3), np.log(50.0))] * d
        if self.optimize_noise:
            bounds.append((np.log(1e-10), np.log(1.0)))

        rng = np.random.default_rng(self.seed)
        best_theta: np.ndarray | None = None
        best_nlml = float("inf")

        for restart in range(self.n_restarts):
            if restart == 0:
                init_ls = np.full(d, 0.5)
                init_sf2 = 1.0
                init_noise = max(self.noise_variance_, 1e-6)
            else:
                init_ls = np.exp(rng.uniform(np.log(0.05), np.log(5.0), size=d))
                init_sf2 = float(np.exp(rng.uniform(np.log(0.1), np.log(5.0))))
                init_noise = float(np.exp(rng.uniform(np.log(1e-8), np.log(1e-2))))

            theta0_list = [np.log(init_sf2), *np.log(init_ls)]
            if self.optimize_noise:
                theta0_list.append(np.log(init_noise))
            theta0 = np.array(theta0_list, dtype=np.float64)

            res = optimize.minimize(
                lambda th: self._nlml_and_grad(th, x_scaled, y_scaled, h_mat),
                theta0,
                method="L-BFGS-B",
                jac=True,
                bounds=bounds,
            )
            if res.fun < best_nlml:
                best_nlml = float(res.fun)
                best_theta = res.x.copy()

        assert best_theta is not None
        sf2 = float(np.exp(best_theta[0]))
        ls = np.exp(best_theta[1 : 1 + d])
        if self.optimize_noise:
            self.noise_variance_ = float(np.exp(best_theta[1 + d]))

        self.signal_variance_ = sf2 * (self._y_std ** 2)
        self.lengthscales_ = ls * self._x_span
        self.log_marginal_likelihood_ = -best_nlml

        k_mat, _ = self._kernel_and_grads(x_scaled, x_scaled, sf2, ls, compute_grads=False)
        n = x_scaled.shape[0]
        k_noisy = k_mat + (self.noise_variance_ + 1e-10) * np.eye(n)
        chol = linalg.cholesky(k_noisy, lower=True)
        self._chol = chol

        if h_mat.shape[1] > 0:
            kinv_h = linalg.cho_solve((chol, True), h_mat)
            ht_kinv_h = h_mat.T @ kinv_h + 1e-10 * np.eye(h_mat.shape[1])
            self._ht_kinv_h_inv = linalg.inv(ht_kinv_h)
            self._kinv_h = kinv_h
            self._beta = self._ht_kinv_h_inv @ (kinv_h.T @ y_scaled)
            resid = y_scaled - h_mat @ self._beta
        else:
            self._ht_kinv_h_inv = None
            self._kinv_h = None
            self._beta = np.zeros(0, dtype=np.float64)
            resid = y_scaled

        self._alpha = linalg.cho_solve((chol, True), resid)
        return self

    def predict(
        self,
        x_test: np.ndarray,
        return_std: bool = True,
        return_cov: bool = False,
    ) -> np.ndarray | tuple[np.ndarray, np.ndarray]:
        """Predict mean (and optionally std or full covariance) at ``x_test``."""
        if (
            self._x_train is None
            or self._x_min is None
            or self._x_span is None
            or self._chol is None
            or self._alpha is None
            or self.lengthscales_ is None
        ):
            raise RuntimeError("GaussianProcessSurrogate has not been fitted.")

        x_arr = np.asarray(x_test, dtype=np.float64)
        is_1d = x_arr.ndim == 1
        if is_1d:
            x_arr = x_arr[None, :]

        x_scaled = (x_arr - self._x_min) / self._x_span
        sf2_scaled = self.signal_variance_ / (self._y_std ** 2)
        ls_scaled = self.lengthscales_ / self._x_span

        k_star, _ = self._kernel_and_grads(
            x_scaled, self._x_train, sf2_scaled, ls_scaled, compute_grads=False
        )
        h_star = self._design_matrix(x_scaled)

        mean_scaled = k_star @ self._alpha
        if h_star.shape[1] > 0 and self._beta is not None:
            mean_scaled = mean_scaled + h_star @ self._beta
        mean = self._y_mean + self._y_std * mean_scaled

        if not return_std and not return_cov:
            return mean[0] if is_1d else mean

        v = linalg.solve_triangular(self._chol, k_star.T, lower=True)

        if return_cov:
            k_ss, _ = self._kernel_and_grads(
                x_scaled, x_scaled, sf2_scaled, ls_scaled, compute_grads=False
            )
            cov_scaled = k_ss - v.T @ v
            if (
                h_star.shape[1] > 0
                and self._kinv_h is not None
                and self._ht_kinv_h_inv is not None
            ):
                u_mat = h_star.T - self._kinv_h.T @ k_star.T
                cov_scaled = cov_scaled + u_mat.T @ self._ht_kinv_h_inv @ u_mat
            cov = (self._y_std ** 2) * 0.5 * (cov_scaled + cov_scaled.T)
            return (mean[0], cov) if is_1d else (mean, cov)

        # Diagonal variance only
        var_scaled = sf2_scaled - np.sum(v * v, axis=0)
        if (
            h_star.shape[1] > 0
            and self._kinv_h is not None
            and self._ht_kinv_h_inv is not None
        ):
            u_mat = h_star.T - self._kinv_h.T @ k_star.T
            var_scaled = var_scaled + np.sum(u_mat * (self._ht_kinv_h_inv @ u_mat), axis=0)
        var = (self._y_std ** 2) * np.maximum(var_scaled, 0.0)
        std = np.sqrt(var)
        return (mean[0], std[0]) if is_1d else (mean, std)
