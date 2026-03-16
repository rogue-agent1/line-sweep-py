#!/usr/bin/env python3
"""Line sweep — detect all intersecting segment pairs."""

def ccw(A, B, C): return (C[1]-A[1])*(B[0]-A[0]) > (B[1]-A[1])*(C[0]-A[0])
def segments_intersect(A, B, C, D):
    return ccw(A,C,D) != ccw(B,C,D) and ccw(A,B,C) != ccw(A,B,D)

def sweep_intersections(segments):
    """segments = [((x1,y1),(x2,y2)),...]. Returns list of intersecting pairs."""
    events = []
    for i, (p, q) in enumerate(segments):
        if p[0] > q[0]: p, q = q, p
        events.append((p[0], 0, i))  # start
        events.append((q[0], 1, i))  # end
    events.sort()
    active = set(); result = []
    for _, typ, idx in events:
        if typ == 0:  # start
            for j in active:
                s1, s2 = segments[idx], segments[j]
                if segments_intersect(s1[0],s1[1],s2[0],s2[1]):
                    result.append((min(idx,j), max(idx,j)))
            active.add(idx)
        else: active.discard(idx)
    return result

def main():
    segs = [((0,0),(4,4)),((0,4),(4,0)),((5,0),(5,5))]
    ints = sweep_intersections(segs)
    print(f"Intersections: {ints}")

if __name__ == "__main__": main()
