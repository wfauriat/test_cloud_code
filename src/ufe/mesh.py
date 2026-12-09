"""Owned 2D quadratic P2/P1 triangular mesh generator."""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.optimize import brentq

from ufe.geometry import DFGGeometry, ObstacleGeometry


@dataclass
class Mesh:
    """Quadratic P2/P1 triangular mesh.

    Invariants
    ----------
    - ``nodes`` has shape ``(n_p2, 2)``, float64. Indices ``0 .. n_p1_nodes - 1``
      are P1 triangle vertices; indices ``n_p1_nodes .. n_p2 - 1`` are edge midpoints.
    - ``triangles`` has shape ``(n_tri, 6)``, int64. Columns ``0, 1, 2`` are
      counter-clockwise P1 vertex indices (``< n_p1_nodes``); columns ``3, 4, 5``
      are edge midpoints for edges ``(0, 1)``, ``(1, 2)``, ``(2, 0)``.
    - ``boundary_edges`` maps boundary tags to ``(n_e, 3)`` int64 arrays
      ``[v0, v1, mid]``.
    - ``boundary_nodes`` maps each tag to a sorted unique 1D int64 array of
      P2 node indices on that boundary.
    - ``curved_triangles`` is a sorted unique 1D int64 array of triangle indices
      that have at least one edge on a curved boundary.
    """

    nodes: np.ndarray
    triangles: np.ndarray
    n_p1_nodes: int
    boundary_edges: dict[str, np.ndarray]
    boundary_nodes: dict[str, np.ndarray]
    curved_triangles: np.ndarray
    metadata: dict[str, Any]

    @property
    def n_p2_nodes(self) -> int:
        return int(self.nodes.shape[0])

    @property
    def n_triangles(self) -> int:
        return int(self.triangles.shape[0])


def _ensure_ccw(nodes_p1: np.ndarray, tri_p1: np.ndarray) -> np.ndarray:
    """Ensure all P1 triangles are counter-clockwise (positive signed area)."""
    p0 = nodes_p1[tri_p1[:, 0]]
    p1 = nodes_p1[tri_p1[:, 1]]
    p2 = nodes_p1[tri_p1[:, 2]]
    area2 = (p1[:, 0] - p0[:, 0]) * (p2[:, 1] - p0[:, 1]) - (p1[:, 1] - p0[:, 1]) * (
        p2[:, 0] - p0[:, 0]
    )
    neg = area2 < 0.0
    if np.any(neg):
        tri_p1 = tri_p1.copy()
        tri_p1[neg, 1], tri_p1[neg, 2] = tri_p1[neg, 2], tri_p1[neg, 1]
    return tri_p1


def _compute_topology_hash(
    n_p1_nodes: int,
    n_p2_nodes: int,
    triangles: np.ndarray,
    boundary_edges: dict[str, np.ndarray],
    curved_triangles: np.ndarray,
) -> str:
    """Compute a deterministic SHA-256 hash of mesh topology (coordinate-independent)."""
    h = hashlib.sha256()
    h.update(f"p1={n_p1_nodes};p2={n_p2_nodes};ntri={triangles.shape[0]}".encode())
    h.update(np.ascontiguousarray(triangles, dtype=np.int64).tobytes())
    for tag in sorted(boundary_edges.keys()):
        h.update(tag.encode("utf-8"))
        h.update(np.ascontiguousarray(boundary_edges[tag], dtype=np.int64).tobytes())
    h.update(np.ascontiguousarray(curved_triangles, dtype=np.int64).tobytes())
    return h.hexdigest()


def _build_p2_mesh(
    nodes_p1: np.ndarray,
    tri_p1: np.ndarray,
    raw_boundary_edges: dict[str, np.ndarray],
    curved_edge_projectors: dict[str, Callable[[np.ndarray], np.ndarray]] | None,
    level: str,
    geometry_dict: dict[str, Any],
) -> Mesh:
    """Promote a P1 triangulation to a quadratic P2/P1 ``Mesh``."""
    nodes_p1 = np.asarray(nodes_p1, dtype=np.float64)
    tri_p1 = _ensure_ccw(nodes_p1, np.asarray(tri_p1, dtype=np.int64))
    n_p1 = int(nodes_p1.shape[0])
    n_tri = int(tri_p1.shape[0])

    # Stack the 3 edges per triangle: (0,1), (1,2), (2,0)
    e01 = np.sort(tri_p1[:, [0, 1]], axis=1)
    e12 = np.sort(tri_p1[:, [1, 2]], axis=1)
    e20 = np.sort(tri_p1[:, [2, 0]], axis=1)
    all_edges = np.vstack([e01, e12, e20])

    unique_edges, inv = np.unique(all_edges, axis=0, return_inverse=True)
    n_edges = int(unique_edges.shape[0])

    mid_coords = 0.5 * (nodes_p1[unique_edges[:, 0]] + nodes_p1[unique_edges[:, 1]])
    triangles = np.column_stack([tri_p1, n_p1 + inv.reshape(3, n_tri).T]).astype(np.int64)

    # Fast packed key lookup for boundary edges
    edge_keys = unique_edges[:, 0] * n_p1 + unique_edges[:, 1]

    boundary_edges: dict[str, np.ndarray] = {}
    boundary_nodes: dict[str, np.ndarray] = {}
    curved_mid_indices_list: list[np.ndarray] = []

    for tag, pairs in raw_boundary_edges.items():
        pairs_arr = np.asarray(pairs, dtype=np.int64)
        if pairs_arr.size == 0:
            boundary_edges[tag] = np.empty((0, 3), dtype=np.int64)
            boundary_nodes[tag] = np.empty((0,), dtype=np.int64)
            continue
        sorted_pairs = np.sort(pairs_arr, axis=1)
        keys = sorted_pairs[:, 0] * n_p1 + sorted_pairs[:, 1]
        pos = np.searchsorted(edge_keys, keys)
        if np.any(pos >= n_edges) or np.any(edge_keys[pos] != keys):
            raise ValueError(f"Boundary edge for tag '{tag}' not found in triangulation.")
        mids = n_p1 + pos.astype(np.int64)
        edges_p2 = np.column_stack([pairs_arr, mids]).astype(np.int64)
        boundary_edges[tag] = edges_p2
        boundary_nodes[tag] = np.unique(edges_p2.ravel()).astype(np.int64)

        if curved_edge_projectors and tag in curved_edge_projectors:
            proj_fn = curved_edge_projectors[tag]
            mid_coords[pos] = proj_fn(mid_coords[pos])
            curved_mid_indices_list.append(mids)

    nodes = np.vstack([nodes_p1, mid_coords]).astype(np.float64)

    if curved_mid_indices_list:
        curved_mids = np.unique(np.concatenate(curved_mid_indices_list))
        is_curved = np.isin(triangles[:, 3:], curved_mids).any(axis=1)
        curved_triangles = np.nonzero(is_curved)[0].astype(np.int64)
    else:
        curved_triangles = np.empty((0,), dtype=np.int64)

    topo_hash = _compute_topology_hash(
        n_p1_nodes=n_p1,
        n_p2_nodes=int(nodes.shape[0]),
        triangles=triangles,
        boundary_edges=boundary_edges,
        curved_triangles=curved_triangles,
    )

    return Mesh(
        nodes=nodes,
        triangles=triangles,
        n_p1_nodes=n_p1,
        boundary_edges=boundary_edges,
        boundary_nodes=boundary_nodes,
        curved_triangles=curved_triangles,
        metadata={
            "level": level,
            "geometry": geometry_dict,
            "topology_hash": topo_hash,
        },
    )


def _graded_1d(start: float, end: float, n: int, dx0: float) -> np.ndarray:
    """Create ``n + 1`` points from ``start`` to ``end`` with initial step ~ ``dx0``."""
    length = end - start
    if n <= 0:
        raise ValueError("n must be positive.")
    if n == 1:
        return np.array([start, end], dtype=np.float64)
    if length <= n * dx0 * 1.01:
        return np.linspace(start, end, n + 1, dtype=np.float64)

    def f(r: float) -> float:
        return dx0 * (r**n - 1.0) / (r - 1.0) - length

    # Find upper bracket where f(r_hi) > 0
    r_hi = 1.1
    while f(r_hi) <= 0.0:
        r_hi = 1.0 + 2.0 * (r_hi - 1.0)
    r = brentq(f, 1.0 + 1e-9, r_hi, xtol=1e-12)
    steps = dx0 * (r ** np.arange(n, dtype=np.float64))
    pts = np.empty(n + 1, dtype=np.float64)
    pts[0] = start
    pts[1:] = start + np.cumsum(steps)
    pts[-1] = end
    return pts


def _split_quad_list(
    quads: list[tuple[int, int, int, int, int]],
) -> np.ndarray:
    """Split quads ``(v00, v10, v11, v01, parity)`` into CCW triangles."""
    tris: list[tuple[int, int, int]] = []
    for v00, v10, v11, v01, parity in quads:
        if parity == 0:
            tris.append((v00, v10, v11))
            tris.append((v00, v11, v01))
        else:
            tris.append((v00, v10, v01))
            tris.append((v10, v11, v01))
    return np.asarray(tris, dtype=np.int64)


_DFG_LEVEL_PARAMS: dict[str, dict[str, int]] = {
    "coarse": {
        "n_up": 3,
        "n_bx": 4,
        "n_wake": 18,
        "n_bot": 2,
        "n_by": 4,
        "n_top": 2,
        "n_rad": 3,
    },
    "campaign": {
        "n_up": 6,
        "n_bx": 8,
        "n_wake": 36,
        "n_bot": 4,
        "n_by": 8,
        "n_top": 4,
        "n_rad": 6,
    },
    "fine": {
        "n_up": 12,
        "n_bx": 16,
        "n_wake": 68,
        "n_bot": 8,
        "n_by": 16,
        "n_top": 8,
        "n_rad": 12,
    },
    "verify": {
        "n_up": 14,
        "n_bx": 20,
        "n_wake": 92,
        "n_bot": 10,
        "n_by": 20,
        "n_top": 10,
        "n_rad": 16,
    },
}


def generate_dfg_mesh(
    level: str = "campaign",
    geometry: DFGGeometry | ObstacleGeometry | dict[str, Any] | None = None,
) -> Mesh:
    """Generate a topology-preserving P2/P1 O-grid + multi-block mesh for the DFG domain.

    Parameters
    ----------
    level:
        One of ``"coarse"`` (~400 tris), ``"campaign"`` (~1,600 tris),
        ``"fine"`` (~6,400 tris), or ``"verify"`` (~11,840 tris).
    geometry:
        Optional ``DFGGeometry``, ``ObstacleGeometry``, or dict of geometry
        parameters. Defaults to the standard Schäfer & Turek 2D-1/2D-2 domain.
    """
    if level not in _DFG_LEVEL_PARAMS:
        raise ValueError(
            f"Unknown level {level!r}; expected one of {sorted(_DFG_LEVEL_PARAMS.keys())}."
        )

    if geometry is None:
        geom = DFGGeometry()
    elif isinstance(geometry, DFGGeometry):
        geom = geometry
    elif isinstance(geometry, ObstacleGeometry):
        geom = DFGGeometry(
            cx=geometry.cx,
            cy=geometry.cy,
            rx=geometry.rx,
            ry=geometry.ry,
            angle=geometry.angle,
        )
    elif isinstance(geometry, dict):
        geom = DFGGeometry(**geometry)
    else:
        raise TypeError(f"Unsupported geometry type: {type(geometry)!r}")

    obs = geom.obstacle
    params = _DFG_LEVEL_PARAMS[level]
    n_up = params["n_up"]
    n_bx = params["n_bx"]
    n_wake = params["n_wake"]
    n_bot = params["n_bot"]
    n_by = params["n_by"]
    n_top = params["n_top"]
    n_rad = params["n_rad"]

    # Bounding box around obstacle for the O-grid
    hx, hy = obs.bounding_half_extents()
    box_hx = max(0.12, 1.8 * hx)
    box_hy = max(0.12, 1.8 * hy)
    x1 = max(0.02, min(geom.cx - box_hx, geom.cx - hx - 0.02))
    x2 = min(geom.L - 0.05, max(geom.cx + box_hx, geom.cx + hx + 0.02))
    y1 = max(0.02, min(geom.cy - box_hy, geom.cy - hy - 0.02))
    y2 = min(geom.H - 0.02, max(geom.cy + box_hy, geom.cy + hy + 0.02))

    # 1D coordinates for the 3x3 outer grid
    x_up = np.linspace(0.0, x1, n_up + 1, dtype=np.float64)
    x_box = np.linspace(x1, x2, n_bx + 1, dtype=np.float64)
    dx_box = (x2 - x1) / n_bx
    x_wake = _graded_1d(x2, geom.L, n_wake, dx_box)
    x_grid = np.concatenate([x_up[:-1], x_box[:-1], x_wake])

    y_bot = np.linspace(0.0, y1, n_bot + 1, dtype=np.float64)
    y_box = np.linspace(y1, y2, n_by + 1, dtype=np.float64)
    y_top = np.linspace(y2, geom.H, n_top + 1, dtype=np.float64)
    y_grid = np.concatenate([y_bot[:-1], y_box[:-1], y_top])

    nx = n_up + n_bx + n_wake
    ny = n_bot + n_by + n_top
    ix_b0, ix_b1 = n_up, n_up + n_bx
    iy_b0, iy_b1 = n_bot, n_bot + n_by

    # Allocate outer P1 vertices (excluding strict interior of the O-grid box)
    outer_vid = np.full((nx + 1, ny + 1), -1, dtype=np.int64)
    p1_coords_list: list[np.ndarray] = []
    vid = 0
    for i in range(nx + 1):
        for j in range(ny + 1):
            if ix_b0 < i < ix_b1 and iy_b0 < j < iy_b1:
                continue
            outer_vid[i, j] = vid
            p1_coords_list.append(np.array([x_grid[i], y_grid[j]], dtype=np.float64))
            vid += 1

    # Collect CCW perimeter vertices of the O-grid box
    perim_vids_list: list[int] = []
    # Bottom edge (left to right)
    for i in range(ix_b0, ix_b1):
        perim_vids_list.append(int(outer_vid[i, iy_b0]))
    # Right edge (bottom to top)
    for j in range(iy_b0, iy_b1):
        perim_vids_list.append(int(outer_vid[ix_b1, j]))
    # Top edge (right to left)
    for i in range(ix_b1, ix_b0, -1):
        perim_vids_list.append(int(outer_vid[i, iy_b1]))
    # Left edge (top to bottom)
    for j in range(iy_b1, iy_b0, -1):
        perim_vids_list.append(int(outer_vid[ix_b0, j]))

    box_perim_vids = np.asarray(perim_vids_list, dtype=np.int64)
    n_theta = int(box_perim_vids.shape[0])
    box_perim_xy = np.asarray([p1_coords_list[k] for k in box_perim_vids], dtype=np.float64)
    obs_perim_xy = obs.project_to_boundary(box_perim_xy)

    # Radial grading from obstacle (s=0) to box perimeter (s=n_rad)
    t_rad = np.linspace(0.0, 1.0, n_rad + 1, dtype=np.float64) ** 1.15
    ogrid_vid = np.empty((n_rad + 1, n_theta), dtype=np.int64)
    for s in range(n_rad):
        w = t_rad[s]
        ring_xy = (1.0 - w) * obs_perim_xy + w * box_perim_xy
        for k in range(n_theta):
            ogrid_vid[s, k] = vid
            p1_coords_list.append(ring_xy[k])
            vid += 1
    ogrid_vid[n_rad, :] = box_perim_vids

    nodes_p1 = np.asarray(p1_coords_list, dtype=np.float64)

    # Build quads for outer blocks and O-grid
    quads: list[tuple[int, int, int, int, int]] = []
    for i in range(nx):
        for j in range(ny):
            if ix_b0 <= i < ix_b1 and iy_b0 <= j < iy_b1:
                continue
            v00 = int(outer_vid[i, j])
            v10 = int(outer_vid[i + 1, j])
            v11 = int(outer_vid[i + 1, j + 1])
            v01 = int(outer_vid[i, j + 1])
            quads.append((v00, v10, v11, v01, (i + j) % 2))

    for s in range(n_rad):
        for k in range(n_theta):
            k_next = (k + 1) % n_theta
            v00 = int(ogrid_vid[s, k])
            v10 = int(ogrid_vid[s + 1, k])
            v11 = int(ogrid_vid[s + 1, k_next])
            v01 = int(ogrid_vid[s, k_next])
            quads.append((v00, v10, v11, v01, (s + k) % 2))

    tri_p1 = _split_quad_list(quads)

    # Raw boundary edge pairs
    inlet_edges = np.column_stack([outer_vid[0, :-1], outer_vid[0, 1:]])
    outlet_edges = np.column_stack([outer_vid[nx, :-1], outer_vid[nx, 1:]])
    bottom_edges = np.column_stack([outer_vid[:-1, 0], outer_vid[1:, 0]])
    top_edges = np.column_stack([outer_vid[:-1, ny], outer_vid[1:, ny]])
    walls_edges = np.vstack([bottom_edges, top_edges])
    obs_ring = ogrid_vid[0, :]
    obstacle_edges = np.column_stack([obs_ring, np.roll(obs_ring, -1)])

    raw_boundary_edges = {
        "inlet": inlet_edges,
        "outlet": outlet_edges,
        "walls": walls_edges,
        "bottom": bottom_edges,
        "top": top_edges,
        "obstacle": obstacle_edges,
    }

    return _build_p2_mesh(
        nodes_p1=nodes_p1,
        tri_p1=tri_p1,
        raw_boundary_edges=raw_boundary_edges,
        curved_edge_projectors={"obstacle": obs.project_to_boundary},
        level=level,
        geometry_dict=geom.to_dict(),
    )


def generate_unit_square_mesh(nx: int, ny: int) -> Mesh:
    """Generate a structured P2/P1 triangular mesh on ``[0, 1] x [0, 1]``."""
    if nx <= 0 or ny <= 0:
        raise ValueError(f"nx and ny must be positive, got nx={nx}, ny={ny}")

    xs = np.linspace(0.0, 1.0, nx + 1, dtype=np.float64)
    ys = np.linspace(0.0, 1.0, ny + 1, dtype=np.float64)
    grid_x, grid_y = np.meshgrid(xs, ys, indexing="ij")
    nodes_p1 = np.column_stack([grid_x.ravel(), grid_y.ravel()])
    vid = np.arange((nx + 1) * (ny + 1), dtype=np.int64).reshape(nx + 1, ny + 1)

    quads: list[tuple[int, int, int, int, int]] = []
    for i in range(nx):
        for j in range(ny):
            v00 = int(vid[i, j])
            v10 = int(vid[i + 1, j])
            v11 = int(vid[i + 1, j + 1])
            v01 = int(vid[i, j + 1])
            quads.append((v00, v10, v11, v01, (i + j) % 2))

    tri_p1 = _split_quad_list(quads)
    raw_boundary_edges = {
        "left": np.column_stack([vid[0, :-1], vid[0, 1:]]),
        "right": np.column_stack([vid[nx, :-1], vid[nx, 1:]]),
        "bottom": np.column_stack([vid[:-1, 0], vid[1:, 0]]),
        "top": np.column_stack([vid[:-1, ny], vid[1:, ny]]),
    }

    return _build_p2_mesh(
        nodes_p1=nodes_p1,
        tri_p1=tri_p1,
        raw_boundary_edges=raw_boundary_edges,
        curved_edge_projectors=None,
        level=f"unit_square_{nx}x{ny}",
        geometry_dict={"nx": int(nx), "ny": int(ny)},
    )


def generate_annulus_mesh(
    n_r: int,
    n_theta: int,
    r_in: float = 0.25,
    r_out: float = 1.0,
    curved: bool = True,
) -> Mesh:
    """Generate a concentric annulus P2/P1 triangular mesh ``r_in <= r <= r_out``."""
    if n_r <= 0 or n_theta < 3:
        raise ValueError(f"Expected n_r >= 1 and n_theta >= 3, got n_r={n_r}, n_theta={n_theta}")
    if r_in <= 0.0 or r_out <= r_in:
        raise ValueError(f"Expected 0 < r_in < r_out, got r_in={r_in}, r_out={r_out}")

    radii = np.linspace(r_in, r_out, n_r + 1, dtype=np.float64)
    thetas = np.linspace(0.0, 2.0 * np.pi, n_theta, endpoint=False, dtype=np.float64)
    rr, tt = np.meshgrid(radii, thetas, indexing="ij")
    nodes_p1 = np.column_stack([(rr * np.cos(tt)).ravel(), (rr * np.sin(tt)).ravel()])
    vid = np.arange((n_r + 1) * n_theta, dtype=np.int64).reshape(n_r + 1, n_theta)

    quads: list[tuple[int, int, int, int, int]] = []
    for s in range(n_r):
        for k in range(n_theta):
            k_next = (k + 1) % n_theta
            v00 = int(vid[s, k])
            v10 = int(vid[s + 1, k])
            v11 = int(vid[s + 1, k_next])
            v01 = int(vid[s, k_next])
            quads.append((v00, v10, v11, v01, (s + k) % 2))

    tri_p1 = _split_quad_list(quads)
    inner_ring = vid[0, :]
    outer_ring = vid[n_r, :]
    raw_boundary_edges = {
        "inner": np.column_stack([inner_ring, np.roll(inner_ring, -1)]),
        "outer": np.column_stack([outer_ring, np.roll(outer_ring, -1)]),
    }

    projectors: dict[str, Callable[[np.ndarray], np.ndarray]] | None = None
    if curved:
        obs_in = ObstacleGeometry(cx=0.0, cy=0.0, rx=r_in, ry=r_in)
        obs_out = ObstacleGeometry(cx=0.0, cy=0.0, rx=r_out, ry=r_out)
        projectors = {
            "inner": obs_in.project_to_boundary,
            "outer": obs_out.project_to_boundary,
        }

    return _build_p2_mesh(
        nodes_p1=nodes_p1,
        tri_p1=tri_p1,
        raw_boundary_edges=raw_boundary_edges,
        curved_edge_projectors=projectors,
        level=f"annulus_{n_r}x{n_theta}",
        geometry_dict={
            "n_r": int(n_r),
            "n_theta": int(n_theta),
            "r_in": float(r_in),
            "r_out": float(r_out),
            "curved": bool(curved),
        },
    )
