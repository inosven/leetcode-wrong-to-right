def stop(v, a):
        t = v/a
        s = v**2/a
        return (t,s)
    
    def safe_gap(v, gap):
        t = gap/v
        return t>=2
    
    def max_curve_speed(R, a_lat):
        return (R*a_lat)**0.5
