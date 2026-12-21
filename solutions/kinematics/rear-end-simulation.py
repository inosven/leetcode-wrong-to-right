# Follow-up: lead car brakes hard at t=0; ego reacts after t_react, then brakes.
# Check the minimum gap over the whole process, not only where both cars stop.

def will_collide(gap, v_ego, v_lead, t_react, a_ego, a_lead, dt=0.001):
    if gap <= 0:
        return True
    if t_react < 0 or a_ego <= 0 or a_lead <= 0 or v_ego < 0 or v_lead < 0:
        raise ValueError("bad input")
    x_ego = 0.0
    x_lead = gap
    t = 0.0
    while v_ego > 0 or v_lead > 0:
        # lead car brakes from t = 0
        v_lead_next = max(0.0, v_lead - a_lead * dt)
        # ego keeps its speed during the reaction time, then brakes
        if t < t_react:
            v_ego_next = v_ego
        else:
            v_ego_next = max(0.0, v_ego - a_ego * dt)
        x_lead = x_lead + (v_lead + v_lead_next) / 2 * dt
        x_ego = x_ego + (v_ego + v_ego_next) / 2 * dt
        v_lead = v_lead_next
        v_ego = v_ego_next
        t = t + dt
        if x_ego >= x_lead:
            return True
    return False
