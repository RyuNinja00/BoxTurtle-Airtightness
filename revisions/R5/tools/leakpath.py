"""Shortest air path between two seed sets on a voxel grid (6-connected BFS by masked dilation)."""
import numpy as np
from scipy import ndimage

ST = ndimage.generate_binary_structure(3, 1)


def shortest_path(air, src, dst, max_steps=4000):
    dist = np.full(air.shape, -1, np.int32)
    front = src & air; dist[front] = 0; seen = front.copy(); step = 0
    while front.any() and step < max_steps:
        hit = front & dst
        if hit.any(): break
        step += 1
        nxt = ndimage.binary_dilation(front, ST) & air & ~seen
        dist[nxt] = step; seen |= nxt; front = nxt
    else:
        return None
    k = np.argwhere(front & dst)[0]; path = [tuple(k)]
    offs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    while dist[path[-1]] > 0:
        z, y, x = path[-1]; d0 = dist[z, y, x]
        for dz, dy, dx in offs:
            q = (z + dz, y + dy, x + dx)
            if all(0 <= q[i] < air.shape[i] for i in range(3)) and dist[q] == d0 - 1:
                path.append(q); break
    return np.array(path[::-1])
