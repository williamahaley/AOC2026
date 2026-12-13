from __future__ import annotations

import math
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass
class Line:
    
    p1: Point
    p2: Point
    slope: int = 0
    slope_intercept: tuple[float | None, float] = (None, 0.0)
    distance: float = 0.0
    
    def __post_init__(self):
        if self.p1 == self.p2:
            raise ValueError("A line needs two distinct points")
        self.slope = self._slope()
        self.slope_intercept = self._slope_intercept()       
        self.distance = self._distance()     

    def _slope(self):
        dx = self.p2.x - self.p1.x
        dy = self.p2.y - self.p1.y
        if dx == 0:
            return None
        return dy / dx

    def _slope_intercept(self) -> tuple[float | None, float]:
        """Return (m, b) for y = mx + b. For a vertical line, returns (None, x)."""
        m = self._slope()
        if m is None:
            return None, self.p1.x
        b = self.p1.y - m * self.p1.x
        return m, b

    def _distance(self) -> float:
        return math.hypot(self.p2.x - self.p1.x, self.p2.y - self.p1.y)
                
    def _midpoint(self) -> Point:
        return Point((self.p1.x + self.p2.x) / 2, (self.p1.y + self.p2.y) / 2)

    def get_standard_form(self: Line) -> tuple[float, float, float]:
        """Return (A, B, C) for Ax + By = C."""
        A = self.p2.y - self.p1.y
        B = self.p1.x - self.p2.x
        C = A * self.p1.x + B * self.p1.y
        return A, B, C


@dataclass
class SquareFromTopLine(Line):
    """A Line treated as the top edge of a square.

    The square is built below the top edge (for a left-to-right line):
    p1 and p2 are the top corners, p3 is below p2, and p4 is below p1.
    Points are listed clockwise starting from the top-left corner.
    """

    p3: Point = field(init=False)
    p4: Point = field(init=False)

    def __post_init__(self):
        super().__post_init__()
        dx = self.p2.x - self.p1.x
        dy = self.p2.y - self.p1.y
        # Rotate the top edge 90 degrees clockwise to get the downward offset.
        offset_x, offset_y = dy, -dx
        self.p3 = Point(self.p2.x + offset_x, self.p2.y + offset_y)
        self.p4 = Point(self.p1.x + offset_x, self.p1.y + offset_y)

    def get_points(self):
        return [self.p1, self.p2, self.p3, self.p4]

# def length(line: Line) -> float:
#     """Length of the segment between the line's two points."""
#     return distance(line.p1, line.p2)
#
# def midpoint(line: Line) -> Point:
#     return Point((line.p1.x + line.p2.x) / 2, (line.p1.y + line.p2.y) / 2)
#
# def are_parallel(l1: Line, l2: Line) -> bool:
#     """Parallel when the direction vectors have zero cross product."""
#     dx1, dy1 = l1.p2.x - l1.p1.x, l1.p2.y - l1.p1.y
#     dx2, dy2 = l2.p2.x - l2.p1.x, l2.p2.y - l2.p1.y
#     return math.isclose(dx1 * dy2 - dy1 * dx2, 0, abs_tol=1e-12)
#
# def are_perpendicular(l1: Line, l2: Line) -> bool:
#     """Perpendicular when the direction vectors have zero dot product."""
#     dx1, dy1 = l1.p2.x - l1.p1.x, l1.p2.y - l1.p1.y
#     dx2, dy2 = l2.p2.x - l2.p1.x, l2.p2.y - l2.p1.y
#     return math.isclose(dx1 * dx2 + dy1 * dy2, 0, abs_tol=1e-12)
#
# def intersection(l1: Line, l2: Line) -> Point | None:
#     """Intersection of two infinite lines, or None if they are parallel."""
#     A1, B1, C1 = standard_form(l1)
#     A2, B2, C2 = standard_form(l2)
#     det = A1 * B2 - A2 * B1
#     if det == 0:
#         return None
#     x = (C1 * B2 - C2 * B1) / det
#     y = (A1 * C2 - A2 * C1) / det
#     return Point(x, y)
#
# def point_to_line_distance(p: Point, line: Line) -> float:
#     """Distance from a point to the infinite line through line.p1 and line.p2."""
#     A, B, C = standard_form(line)
#     return abs(A * p.x + B * p.y - C) / math.hypot(A, B)