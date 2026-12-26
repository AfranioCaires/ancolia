import math

from ancolia.geometry.types import Point


def add(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def subtract(a: Point, b: Point) -> Point:
    return a[0] - b[0], a[1] - b[1]


def dot(a: Point, b: Point) -> float:
    return a[0] * b[0] + a[1] * b[1]


def cross(a: Point, b: Point) -> float:
    return a[0] * b[1] - a[1] * b[0]


def interpolate(a: Point, b: Point, t: float) -> Point:
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t


def towards(origin: Point, target: Point, distance: float) -> Point:
    return interpolate(origin, target, distance / math.dist(origin, target))


def unit(v: Point) -> Point:
    length = math.hypot(*v)
    return v[0] / length, v[1] / length


def direction(a: Point, b: Point) -> Point:
    return unit(subtract(b, a))


def left_of(heading: Point, length: float) -> Point:
    return -heading[1] * length, heading[0] * length
