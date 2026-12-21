# SI units throughout: m, s, m/s, m/s^2

def stop(v, a):
    """Constant deceleration a from speed v -> (stop time, stop distance)."""
    if a <= 0 or v < 0:
        raise ValueError("need a > 0, v >= 0")
    t = v / a
    s = v ** 2 / (2 * a)
    return (t, s)


def safe_gap(v, gap):
    """Two-second rule -> (time headway, safe)."""
    if v < 0:
        raise ValueError("need v >= 0")
    if gap <= 0:              # already touching / overlapping
        return (0.0, False)
    if v == 0:                # standing still never closes the gap
        return (float('inf'), True)
    t = gap / v
    return (t, t >= 2)


def max_curve_speed(R, a_lat):
    """a = v^2 / R  ->  v = sqrt(a_lat * R)."""
    if R <= 0 or a_lat <= 0:  # a negative ** 0.5 would silently return a complex number
        raise ValueError("need R > 0, a_lat > 0")
    return (R * a_lat) ** 0.5
