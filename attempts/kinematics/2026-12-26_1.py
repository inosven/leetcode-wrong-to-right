# Kinematics — 2026-12-26 (A, 10min; limit 10min)
# Verbatim (indentation as pasted; run as top-level functions).
# First run: all examples and ValueError cases correct. Hand-run matched the code.

def stop(v,a):
        if v<0 or a<=0:
            raise ValueError(f"Invalid input: {v!r} or {a!r}")
        t = v/a
        s = v**2/(2*a)
        return t,s
    
    def safe_gap(v, gap):
        if v<=0 or gap<=0:
            raise ValueError(f"Invalid input: {v!r} or {gap!r}")

        t = gap/v
        return t,t>=2

    def max_curve_speed(R, a_lat):
        if R <=0 or a_lat<0:
            raise ValueError(f"Invalid input: {R!r} or {a_lat!r}")

        v = (R * a_lat)**0.5
        return v
