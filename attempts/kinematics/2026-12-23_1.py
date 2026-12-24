# Kinematics — 2026-12-23 attempt 1 (B, 10min)

# ---------- v1 ----------
#     def stop(v,a):
#         if v < 0 or a <= 0:
#             raise ValueError
#         t = v/a
#         s = (v**2/2*a)
#         return t, s
#
#     def safe_gap(v, gap):
#         if gap <=0:
#             raise ValueError
#         if v <= 0:
#             t == float('inf')
#         else:
#             t = gap/v
#
#         return t >=2
#
#     def max_curve_speed(R, a_lat):
#         if R <=0 or a_lat<= 0:
#             raise ValueError
#         return (2 * R * a_lat)**0.5

# ---------- final (indentation as pasted: one level in, no class / self) ----------
    def stop(v,a):
        if v < 0 or a <= 0:
            raise ValueError
        t = v/a
        s = v**2/(2*a)
        return t, s

    def safe_gap(v, gap):
        if gap <=0:
            raise ValueError
        if v <= 0:
            t = float('inf')
        else:
            t = gap/v
            
        return (t,t >=2)
    
    def max_curve_speed(R, a_lat):
        if R <=0 or a_lat<= 0:
            raise ValueError
        return (R * a_lat)**0.5
