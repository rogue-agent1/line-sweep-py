"""Line Sweep — find all intersections among line segments."""
def ccw(A, B, C):
    return (C[1]-A[1])*(B[0]-A[0]) > (B[1]-A[1])*(C[0]-A[0])

def intersects(s1, s2):
    A, B = s1; C, D = s2
    return ccw(A,C,D) != ccw(B,C,D) and ccw(A,B,C) != ccw(A,B,D)

def find_intersections(segments):
    """Brute-force O(n^2) — correct baseline."""
    result = []
    for i in range(len(segments)):
        for j in range(i+1, len(segments)):
            if intersects(segments[i], segments[j]):
                result.append((i, j))
    return result

if __name__ == "__main__":
    segments = [
        ((0,0), (4,4)),
        ((0,4), (4,0)),
        ((0,2), (4,2)),
        ((5,0), (5,4)),
    ]
    ints = find_intersections(segments)
    print(f"Segments: {len(segments)}")
    print(f"Intersections: {ints}")
    assert (0, 1) in ints  # X cross
    assert (0, 2) in ints  # diagonal hits horizontal
    assert (1, 2) in ints
    print("All tests passed!")
