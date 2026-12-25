// the front view: elbows a fist away from the body. The book's player seen from the front (pbfFront above), the
// keys nearest to us; the dashed line from the body to each elbow is green when the gap is right
function penFrontShapes(gap, ok) {
  const V = { s: 1, ox: 75, oy: 162, w: 1.05 };
  return [{ k: 'raw', hw: V.w, svg: pbfFront(V, gap, { who: penWho('girl'), mark: ok ? PEN_G : PEN_C }) }];
}
