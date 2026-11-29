// Largest scale that fits the rotated vertices inside the camera frustum.
export function fitProjection(vertices, aspect, distance, verticalTangent, margin = 0.91) {
  const vertical = verticalTangent * margin, horizontal = vertical * aspect;
  let limit = 2;
  for (const [x, y, z] of vertices) {
    const dx = Math.abs(x) + horizontal * z, dy = Math.abs(y) + vertical * z;
    if (dx > 0) limit = Math.min(limit, horizontal * distance / dx);
    if (dy > 0) limit = Math.min(limit, vertical * distance / dy);
    if (z > 0) limit = Math.min(limit, (distance - 0.2) / z);
  }
  return Math.max(0.001, limit);
}
