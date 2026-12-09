"""Parametric case definition, geometry bounds validation, and topology-preserving meshing."""

from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from typing import Any

import numpy as np

from ufe.elements import p2_basis_grad, triangle_quadrature
from ufe.geometry import DFGGeometry, ObstacleGeometry
from ufe.mesh import Mesh, generate_dfg_mesh
from ufe.steady import STATUS_MESH_ERROR, STATUS_OK

# Verified valid geometry bounds that preserve positive P2 Jacobian determinants
# and identical mesh topology across all DFG mesh levels.
VALID_GEOMETRY_BOUNDS: dict[str, tuple[float, float]] = {
    "cx": (0.15, 0.35),
    "cy": (0.16, 0.25),
    "rx": (0.035, 0.065),
    "ry": (0.035, 0.065),
    "angle": (-0.25 * math.pi, 0.25 * math.pi),
}

# Precomputed reference sample points on the unit triangle for curved P2 detJ checks.
_REF_SAMPLE_PTS = np.array(
    [(i / 6.0, j / 6.0) for i in range(7) for j in range(7 - i)],
    dtype=np.float64,
)
_DPHI_SAMPLE = p2_basis_grad(_REF_SAMPLE_PTS[:, 0], _REF_SAMPLE_PTS[:, 1])


@dataclass(frozen=True)
class ParametricCase:
    """Parametric flow and obstacle geometry specification for DFG channel flows."""

    U_max: float = 0.3
    nu: float = 1e-3
    inflow_asymmetry: float = 0.0
    cx: float = 0.2
    cy: float = 0.2
    rx: float = 0.05
    ry: float = 0.05
    angle: float = 0.0
    L: float = 2.2
    H: float = 0.41

    def to_geometry(self) -> DFGGeometry:
        """Construct ``DFGGeometry`` for this case (raises ``ValueError`` if invalid)."""
        return DFGGeometry(
            L=float(self.L),
            H=float(self.H),
            cx=float(self.cx),
            cy=float(self.cy),
            rx=float(self.rx),
            ry=float(self.ry),
            angle=float(self.angle),
        )

    def to_dict(self) -> dict[str, float]:
        """Return parameter dictionary."""
        return {k: float(v) for k, v in asdict(self).items()}

    @classmethod
    def from_dict(cls, params: Mapping[str, float]) -> ParametricCase:
        """Build a ``ParametricCase`` from a dictionary, using defaults for omitted keys."""
        u_max = params.get("U_max", params.get("u_max", 0.3))
        return cls(
            U_max=float(u_max),
            nu=float(params.get("nu", 1e-3)),
            inflow_asymmetry=float(params.get("inflow_asymmetry", 0.0)),
            cx=float(params.get("cx", 0.2)),
            cy=float(params.get("cy", 0.2)),
            rx=float(params.get("rx", 0.05)),
            ry=float(params.get("ry", 0.05)),
            angle=float(params.get("angle", 0.0)),
            L=float(params.get("L", 2.2)),
            H=float(params.get("H", 0.41)),
        )

    def reynolds_number(self) -> float:
        """Return Reynolds number based on mean inflow velocity and projected height."""
        obs = ObstacleGeometry(
            cx=float(self.cx),
            cy=float(self.cy),
            rx=float(self.rx),
            ry=float(self.ry),
            angle=float(self.angle),
        )
        _, hy = obs.bounding_half_extents()
        u_bar = (2.0 / 3.0) * float(self.U_max)
        return u_bar * (2.0 * hy) / float(self.nu)


@dataclass
class MeshValidationResult:
    """Result of geometry validation and mesh generation."""

    ok: bool
    status: str
    mesh: Mesh | None
    geometry: DFGGeometry | None
    min_det_j: float
    topology_hash: str
    error_message: str = ""


def compute_min_det_j(mesh: Mesh, quad_degree: int = 6) -> float:
    """Compute minimum Jacobian determinant across all straight and curved P2 triangles."""
    nodes = mesh.nodes
    tris = mesh.triangles
    n_tri = tris.shape[0]
    if n_tri == 0:
        return 0.0

    curved_idx = np.asarray(mesh.curved_triangles, dtype=np.int64)
    is_curved = np.zeros(n_tri, dtype=bool)
    if curved_idx.size > 0:
        is_curved[curved_idx] = True
    straight_idx = np.flatnonzero(~is_curved)

    min_det = float("inf")
    if straight_idx.size > 0:
        t_s = tris[straight_idx, :3]
        v0 = nodes[t_s[:, 0]]
        e1 = nodes[t_s[:, 1]] - v0
        e2 = nodes[t_s[:, 2]] - v0
        det_s = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
        min_det = min(min_det, float(np.min(det_s)))

    if curved_idx.size > 0:
        coords = nodes[tris[curved_idx]]  # (n_c, 6, 2)
        # Check on both dense sample grid and quadrature points
        q_pts, _ = triangle_quadrature(quad_degree)
        dphi_q = p2_basis_grad(q_pts[:, 0], q_pts[:, 1])
        for dphi in (_DPHI_SAMPLE, dphi_q):
            jac = np.einsum("ead,qab->eqdb", coords, dphi)
            det_c = jac[:, :, 0, 0] * jac[:, :, 1, 1] - jac[:, :, 0, 1] * jac[:, :, 1, 0]
            min_det = min(min_det, float(np.min(det_c)))

    return min_det


def validate_geometry(
    case: ParametricCase | DFGGeometry | Mapping[str, Any],
    *,
    min_wall_clearance: float = 0.03,
    min_inlet_clearance: float = 0.03,
    min_outlet_clearance: float = 0.06,
) -> tuple[bool, str]:
    """Validate physical and geometric parameters before meshing.

    Checks positivity, finiteness, and sufficient clearance from channel walls
    and inlet/outlet so that the O-grid box strictly encloses the obstacle.
    """
    if isinstance(case, DFGGeometry):
        p = ParametricCase(
            L=case.L,
            H=case.H,
            cx=case.cx,
            cy=case.cy,
            rx=case.rx,
            ry=case.ry,
            angle=case.angle,
        )
    elif isinstance(case, Mapping):
        p = ParametricCase.from_dict(case)
    elif isinstance(case, ParametricCase):
        p = case
    else:
        return False, f"Unsupported case type: {type(case)!r}"

    vals = [p.U_max, p.nu, p.inflow_asymmetry, p.cx, p.cy, p.rx, p.ry, p.angle, p.L, p.H]
    if not all(math.isfinite(float(v)) for v in vals):
        return False, "All parameters must be finite."

    if p.U_max <= 0.0:
        return False, f"U_max must be positive, got {p.U_max}"
    if p.nu <= 0.0:
        return False, f"nu must be positive, got {p.nu}"
    if p.L <= 0.0 or p.H <= 0.0:
        return False, f"Channel dimensions must be positive, got L={p.L}, H={p.H}"
    if p.rx <= 0.0 or p.ry <= 0.0:
        return False, f"Obstacle semi-axes must be positive, got rx={p.rx}, ry={p.ry}"

    obs = ObstacleGeometry(cx=p.cx, cy=p.cy, rx=p.rx, ry=p.ry, angle=p.angle)
    hx, hy = obs.bounding_half_extents()

    if p.cx - hx <= min_inlet_clearance:
        return (
            False,
            f"Obstacle too close to inlet (cx - hx = {p.cx - hx:.4f} <= {min_inlet_clearance})",
        )
    if p.cx + hx >= p.L - min_outlet_clearance:
        return (
            False,
            f"Obstacle too close to outlet (cx + hx = {p.cx + hx:.4f} >= {p.L - min_outlet_clearance:.4f})",
        )
    if p.cy - hy <= min_wall_clearance:
        return (
            False,
            f"Obstacle too close to bottom wall (cy - hy = {p.cy - hy:.4f} <= {min_wall_clearance})",
        )
    if p.cy + hy >= p.H - min_wall_clearance:
        return (
            False,
            f"Obstacle too close to top wall (cy + hy = {p.cy + hy:.4f} >= {p.H - min_wall_clearance:.4f})",
        )

    # Ensure O-grid box [x1, x2] x [y1, y2] in generate_dfg_mesh strictly encloses obstacle
    box_hx = max(0.12, 1.8 * hx)
    box_hy = max(0.12, 1.8 * hy)
    x1 = max(0.02, min(p.cx - box_hx, p.cx - hx - 0.02))
    x2 = min(p.L - 0.05, max(p.cx + box_hx, p.cx + hx + 0.02))
    y1 = max(0.02, min(p.cy - box_hy, p.cy - hy - 0.02))
    y2 = min(p.H - 0.02, max(p.cy + box_hy, p.cy + hy + 0.02))
    if not (x1 < p.cx - hx and p.cx + hx < x2 and y1 < p.cy - hy and p.cy + hy < y2):
        return False, "O-grid bounding box does not strictly enclose obstacle."

    return True, ""


def build_validated_mesh(
    case: ParametricCase | DFGGeometry | Mapping[str, Any],
    level: str = "campaign",
    quad_degree: int = 6,
) -> MeshValidationResult:
    """Validate geometry, generate DFG mesh, and verify positive P2 Jacobian determinants."""
    ok, err = validate_geometry(case)
    if not ok:
        return MeshValidationResult(
            ok=False,
            status=STATUS_MESH_ERROR,
            mesh=None,
            geometry=None,
            min_det_j=float("nan"),
            topology_hash="",
            error_message=err,
        )

    if isinstance(case, DFGGeometry):
        geom = case
    elif isinstance(case, Mapping):
        geom = ParametricCase.from_dict(case).to_geometry()
    else:
        geom = case.to_geometry()

    try:
        mesh = generate_dfg_mesh(level=level, geometry=geom)
        min_dj = compute_min_det_j(mesh, quad_degree=quad_degree)
    except Exception as exc:  # noqa: BLE001
        return MeshValidationResult(
            ok=False,
            status=STATUS_MESH_ERROR,
            mesh=None,
            geometry=geom,
            min_det_j=float("nan"),
            topology_hash="",
            error_message=f"{type(exc).__name__}: {exc}",
        )

    if not math.isfinite(min_dj) or min_dj <= 0.0:
        return MeshValidationResult(
            ok=False,
            status=STATUS_MESH_ERROR,
            mesh=None,
            geometry=geom,
            min_det_j=min_dj,
            topology_hash=str(mesh.metadata.get("topology_hash", "")),
            error_message=f"Tangled or degenerate mesh element detected (min_detJ={min_dj}).",
        )

    return MeshValidationResult(
        ok=True,
        status=STATUS_OK,
        mesh=mesh,
        geometry=geom,
        min_det_j=min_dj,
        topology_hash=str(mesh.metadata.get("topology_hash", "")),
        error_message="",
    )
