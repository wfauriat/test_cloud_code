"""Analytical geometry definitions and boundary projections for 2D domains."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np


@dataclass(frozen=True)
class ObstacleGeometry:
    """Analytical circular or elliptical obstacle centered at ``(cx, cy)``.

    Parameters
    ----------
    cx, cy:
        Center coordinates of the obstacle.
    rx, ry:
        Semi-axes along the local (unrotated) x and y directions.
    angle:
        Counter-clockwise rotation angle in radians.
    """

    cx: float = 0.2
    cy: float = 0.2
    rx: float = 0.05
    ry: float = 0.05
    angle: float = 0.0

    def __post_init__(self) -> None:
        if self.rx <= 0.0 or self.ry <= 0.0:
            raise ValueError(f"Obstacle semi-axes must be positive, got rx={self.rx}, ry={self.ry}")

    @property
    def is_circle(self) -> bool:
        """Return True if the obstacle is circular."""
        return np.isclose(self.rx, self.ry, rtol=1e-12, atol=1e-15)

    def _to_local(self, pts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        dx = pts[..., 0] - self.cx
        dy = pts[..., 1] - self.cy
        if self.angle == 0.0:
            return dx, dy
        c = np.cos(self.angle)
        s = np.sin(self.angle)
        return c * dx + s * dy, -s * dx + c * dy

    def _to_global(self, u: np.ndarray, v: np.ndarray) -> np.ndarray:
        if self.angle == 0.0:
            x = self.cx + u
            y = self.cy + v
        else:
            c = np.cos(self.angle)
            s = np.sin(self.angle)
            x = self.cx + c * u - s * v
            y = self.cy + s * u + c * v
        return np.stack([x, y], axis=-1)

    def boundary_point(self, theta: np.ndarray | float) -> np.ndarray:
        """Evaluate exact point(s) on the obstacle boundary at parameter ``theta``."""
        theta_arr = np.asarray(theta, dtype=np.float64)
        u = self.rx * np.cos(theta_arr)
        v = self.ry * np.sin(theta_arr)
        return self._to_global(u, v)

    def level_set(self, pts: np.ndarray) -> np.ndarray:
        """Evaluate implicit ellipse function ``(u/rx)^2 + (v/ry)^2 - 1``."""
        pts_arr = np.asarray(pts, dtype=np.float64)
        u, v = self._to_local(pts_arr)
        return (u / self.rx) ** 2 + (v / self.ry) ** 2 - 1.0

    def project_to_boundary(self, pts: np.ndarray) -> np.ndarray:
        """Project point(s) onto the exact analytical circle/ellipse boundary.

        Uses radial projection in normalized local coordinates ``(u/rx, v/ry)``,
        which is exact closest-point projection for circles and preserves smooth
        monotonic parameterization for ellipses.
        """
        pts_arr = np.asarray(pts, dtype=np.float64)
        u, v = self._to_local(pts_arr)
        u_scaled = u / self.rx
        v_scaled = v / self.ry
        norm = np.hypot(u_scaled, v_scaled)
        if np.any(norm == 0.0):
            raise ValueError("Cannot project obstacle center point onto boundary.")
        u_proj = self.rx * (u_scaled / norm)
        v_proj = self.ry * (v_scaled / norm)
        return self._to_global(u_proj, v_proj)

    def distance_to_boundary(self, pts: np.ndarray) -> np.ndarray:
        """Return unsigned Euclidean distance from point(s) to the obstacle boundary.

        For circles this is exact ``|r - R|``; for general ellipses it uses
        damped Newton iteration on the closest-point equation.
        """
        pts_arr = np.asarray(pts, dtype=np.float64)
        scalar = pts_arr.ndim == 1
        if scalar:
            pts_arr = pts_arr[None, :]

        u, v = self._to_local(pts_arr)
        if self.is_circle:
            dist = np.abs(np.hypot(u, v) - self.rx)
            return dist[0] if scalar else dist

        # Closest-point Newton iteration in the first quadrant by symmetry.
        au = np.abs(u)
        av = np.abs(v)
        theta = np.arctan2(av / self.ry, au / self.rx)
        a, b = self.rx, self.ry
        for _ in range(12):
            ct = np.cos(theta)
            st = np.sin(theta)
            f = (a * a - b * b) * ct * st - au * a * st + av * b * ct
            df = (a * a - b * b) * (ct * ct - st * st) - au * a * ct - av * b * st
            step = np.where(np.abs(df) > 1e-15, f / df, 0.0)
            theta = np.clip(theta - step, 0.0, 0.5 * np.pi)
            if np.max(np.abs(step)) < 1e-14:
                break

        dist = np.hypot(au - a * np.cos(theta), av - b * np.sin(theta))
        return dist[0] if scalar else dist

    def bounding_half_extents(self) -> tuple[float, float]:
        """Return axis-aligned bounding half-extents ``(hx, hy)`` of the rotated ellipse."""
        c = np.cos(self.angle)
        s = np.sin(self.angle)
        hx = float(np.hypot(self.rx * c, self.ry * s))
        hy = float(np.hypot(self.rx * s, self.ry * c))
        return hx, hy

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class DFGGeometry:
    """Domain geometry for the DFG 2D channel-with-obstacle benchmark.

    Default parameters correspond to the Schäfer & Turek (1996) 2D-1 / 2D-2
    benchmark: ``[0, 2.2] x [0, 0.41]`` with circular cylinder of diameter 0.1
    centered at ``(0.2, 0.2)``.
    """

    L: float = 2.2
    H: float = 0.41
    cx: float = 0.2
    cy: float = 0.2
    rx: float = 0.05
    ry: float = 0.05
    angle: float = 0.0

    def __post_init__(self) -> None:
        if self.L <= 0.0 or self.H <= 0.0:
            raise ValueError(f"Channel dimensions must be positive, got L={self.L}, H={self.H}")
        obs = self.obstacle
        hx, hy = obs.bounding_half_extents()
        if self.cx - hx <= 0.0 or self.cx + hx >= self.L:
            raise ValueError("Obstacle extends outside channel x-bounds [0, L].")
        if self.cy - hy <= 0.0 or self.cy + hy >= self.H:
            raise ValueError("Obstacle extends outside channel y-bounds [0, H].")

    @property
    def obstacle(self) -> ObstacleGeometry:
        """Return the ``ObstacleGeometry`` for this domain."""
        return ObstacleGeometry(
            cx=self.cx,
            cy=self.cy,
            rx=self.rx,
            ry=self.ry,
            angle=self.angle,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
