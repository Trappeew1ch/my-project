def get_spn(toponym):
    envelope = toponym["boundedBy"]["Envelope"]
    
    l, b = map(float, envelope["lowerCorner"].split())
    r, t = map(float, envelope["upperCorner"].split())
    
    dx = abs(r - l)
    dy = abs(t - b)
    
    return f"{dx},{dy}"