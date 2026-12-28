# d3-geo API reference (vendored v2.0.2)

Detail for
`~/.claude/skills/cari-ide-bisnis-lokasi/node/node_modules/d3-geo/README.md`.
All point inputs below are `[longitude, latitude]` in degrees unless
stated radians. Methods shown with an optional argument follow the
getter/setter pattern: no argument returns the current value; an argument
sets it.

## Paths

The path generator resembles d3-shape's shape generators. Paths work with
projections or transforms, or render planar geometry directly to Canvas
or SVG.

- `d3.geoPath([projection[, context]])` — new path generator; a given
  projection/context sets the current projection/context.
- `path(object[, arguments…])` — render a GeoJSON Point, MultiPoint,
  LineString, MultiLineString, Polygon, MultiPolygon, GeometryCollection,
  Feature, or FeatureCollection, plus the coordinate-less type `Sphere`
  (globe outline). Extra arguments are passed to the pointRadius accessor.
  One FeatureCollection path is typically faster than many path elements;
  separate elements ease styling/interaction. Canvas is typically faster
  than SVG and recommended for dynamic/interactive projections, at more
  styling/interaction effort.
- `path.area(object)` — projected planar area (usually px²). Point,
  MultiPoint, LineString, MultiLineString: 0. Polygon/MultiPolygon:
  exterior minus holes. Observes projection clipping. Planar counterpart
  of `geoArea`.
- `path.bounds(object)` — `[[x₀,y₀],[x₁,y₁]]` projected box (usually px);
  minimum latitude is typically maximum y. Observes clipping. Counterpart
  of `geoBounds`; handy for zooming to a feature.
- `path.centroid(object)` — projected centroid (usually px), for labels /
  symbol maps / scaling around a center. Observes clipping. Counterpart
  of `geoCentroid`.
- `path.measure(object)` — projected length (usually px). Point/MultiPoint:
  0. Polygon/MultiPolygon: summed ring lengths. Observes clipping.
  Counterpart of `geoLength`.
- `path.projection([projection])` — default `null` = identity: raw
  coordinates rendered directly (fast pre-projected or equirectangular
  rendering). Any object exposing `stream()` can serve, enabling custom
  projections/transforms.
- `path.context([context])` — default `null`: the generator returns an SVG
  path string. Non-null: it calls `beginPath()`, `moveTo(x,y)`,
  `lineTo(x,y)`, `arc(x,y,radius,startAngle,endAngle)`, `closePath()` on
  the context (a CanvasRenderingContext2D subset).
- `path.pointRadius([radius])` — Point/MultiPoint radius, default 4.5;
  a constant or a per-feature function receiving the path generator's
  extra arguments. `d3.symbol` + a projection is the more flexible option.

## Projection interface

- `projection(point)` — `[x,y]` (usually px), or `null` when the point has
  no defined position (e.g. outside clipping bounds).
- `projection.invert(point)` — `[longitude,latitude]`, or `null`; only on
  invertible projections.
- `projection.stream(stream)` — projection stream for an output stream.
  Pipeline: convert to radians, rotate on three axes, clip to a small
  circle or cut at the antimeridian, project with adaptive resampling,
  scale, translate.
- `projection.preclip([fn])` / `projection.postclip([fn])` — spherical /
  cartesian clipping function (see Clipping).
- `projection.clipAngle([angle])` — clipping-circle radius in degrees;
  `null` (default) switches to antimeridian cutting. Independent of
  clipExtent.
- `projection.clipExtent([extent])` — viewport clip `[[x₀,y₀],[x₁,y₁]]` px
  (left, top, right, bottom); `null` (default) = no viewport clipping.
  Independent of clipAngle.
- `projection.scale([scale])` — default is projection-specific; linear in
  projected distance but not comparable across projections.
- `projection.translate([tx,ty])` — default `[480,250]`, placing ⟨0°,0°⟩ at
  the center of 960×500; determines pixel coordinates of the center.
- `projection.center([center])` — default `[0,0]`.
- `projection.angle([angle])` — post-projection planar rotation, degrees,
  default 0. Rotating during rendering (e.g. `context.rotate`) may be faster.
- `projection.reflectX([reflect])` — negate x; default false. For sky /
  astronomical data seen from below (right ascension points left, north up).
- `projection.reflectY([reflect])` — negate y; default false. Converts
  y-up spatial reference systems to y-down Canvas/SVG.
- `projection.rotate([angles])` — three-axis spherical rotation
  `[lambda,phi,gamma]` degrees (yaw, pitch, roll); gamma defaults 0;
  default rotation `[0,0,0]`. See `geoRotation`.
- `projection.precision([precision])` — adaptive-resampling threshold in
  px (Douglas–Peucker distance), default √0.5 ≈ 0.70710.
- `projection.fitExtent(extent, object)` — set scale/translate to fit the
  GeoJSON object centered in `[[x₀,y₀],[x₁,y₁]]`; returns the projection.
  Clip extent is ignored; the bounding box uses precision at effective
  scale 150. Example: `d3.geoTransverseMercator().rotate([74.5,-38-50/60])
  .fitExtent([[20,20],[940,480]], nj)` fits New Jersey in 960×500 with
  20px padding.
- `projection.fitSize([width,height], object)` = fitExtent with top-left
  `[0,0]`. `fitWidth(width, object)` / `fitHeight(height, object)` derive
  the other dimension from the object's aspect ratio.

## Named projections

Each also exposes a `…Raw` point function (see Raw projections) except
`geoAlbers` and `geoAlbersUsa`, for which none is listed.

- Azimuthal (sphere onto a plane): `geoAzimuthalEqualArea`,
  `geoAzimuthalEquidistant`, `geoGnomonic`, `geoOrthographic`,
  `geoStereographic`.
- `geoEqualEarth` — Equal Earth (Šavrič et al., 2018).
- Composite: `geoAlbersUsa` — lower-48 via `geoAlbers` plus separate
  conic equal-area Alaska and Hawaii in two rectangular insets; Alaska at
  0.35× true relative
  area. Composite projections have fixed clip/center/rotation and do not
  support `center`, `rotate`, `clipAngle`, or `clipExtent`. Extensions:
  geo-albers-usa-territories (all US territories),
  d3-composite-projections.
- Conic (sphere onto a cone, unrolled; `conic.parallels([parallels])` sets
  the two standard parallels): `geoAlbers` (US configuration of
  conic equal-area), `geoConicConformal` (parallels default [30°,30°],
  flat top), `geoConicEqualArea`, `geoConicEquidistant`. Conic Raw
  functions take `(phi0, phi1)`.
- Cylindrical (sphere onto a containing cylinder, unrolled;
  pseudocylindrical projections generalize these): `geoEquirectangular`
  (plate carrée),
  `geoMercator` and `geoTransverseMercator` (both default clipExtent makes
  the world a square, clipped near ±85° latitude), `geoNaturalEarth1`
  (Tom Patterson; neither conformal nor equal-area; appealing small-scale
  world maps).
- Many more projections live in d3-geo-projection.

## Raw projections and custom projections

Raw projections take `[lambda,phi]` in **radians** and return `[x,y]`,
typically in a unit square centered at the origin; `project.invert(x,y)`
is the inverse where defined. They feed `geoProjection` /
`geoProjectionMutator` and enable deriving related projections.

- `d3.geoProjection(project)` — wrap a raw function; scale, translate,
  center, and rotation are applied automatically, so `project` need not
  handle them. If `project.invert` exists, the projection exposes
  `invert`. Spherical Mercator:
  `d3.geoProjection((x,y) => [x, Math.log(Math.tan(Math.PI/4 + y/2))])`.
- `d3.geoProjectionMutator(factory)` — `factory(…)` returns a raw
  projection; returns a `mutate` function that swaps the raw projection
  and returns the wrapped projection. Used e.g. for conic parallels:
  keep `phi0/phi1`, `mutate = d3.geoProjectionMutator(conicFactory)`,
  `projection = mutate(phi0,phi1)`, and a `parallels` setter calling
  `mutate(phi0=+_[0], phi1=+_[1])`. `mutate` is usually not exposed.

## Spherical math

- `d3.geoArea(object)` — spherical area in steradians.
- `d3.geoBounds(object)` — `[[left,bottom],[right,top]]` in degrees.
- `d3.geoCentroid(object)` — spherical centroid.
- `d3.geoDistance(a,b)` — great-arc distance in radians; the spherical
  equivalent of `path.measure` on a two-point LineString.
- `d3.geoLength(object)` — great-arc length in radians; polygons count
  exterior plus interior rings.
- `d3.geoInterpolate(a,b)` — interpolator `t` in [0,1] along the great arc
  from a to b; antipodal points pick an arbitrary great arc.
- `d3.geoContains(object, point)` — containment test: exact for
  Point/MultiPoint, always true for Sphere, epsilon threshold otherwise.
- `d3.geoRotation(angles)` — rotation function for `[lambda,phi,gamma]`
  degrees (gamma default 0); `rotation(point)` rotates,
  `rotation.invert(point)` un-rotates.

## Spherical shapes

A great arc needs no generator: pass a LineString to `geoPath`; projections
interpolate intermediate points along great arcs.

- `d3.geoCircle()` — circle generator; `circle(…arguments)` returns a
  Polygon approximating a spherical circle. Accessors `center` (default
  `[0,0]`), `radius` (default 90°), `precision` (default 6°) each accept a
  value or a function invoked with the generator's arguments. Small
  circles do not follow great arcs, so the polygon is approximate; smaller
  precision is more accurate and costlier.
- `d3.geoGraticule()` — meridian/parallel grid showing distortion; default
  every 10° between ±80° latitude, polar meridians every 90°.
  `graticule()` returns a MultiLineString; `lines()` an array of
  LineStrings; `outline()` a Polygon of the extent. `extent` sets major
  and minor extents together (getter returns minor); `extentMajor` default
  ⟨⟨-180°,-90°+ε⟩,⟨180°,90°-ε⟩⟩; `extentMinor` default
  ⟨⟨-180°,-80°-ε⟩,⟨180°,80°+ε⟩⟩. `step` sets major and minor steps
  (getter returns minor); `stepMajor` default ⟨90°,360°⟩; `stepMinor`
  default ⟨10°,10°⟩. `precision` default 2.5°.
  `d3.geoGraticule10()` = `d3.geoGraticule()()`.

## Streams

Geometry is transformed by a synchronous sequence of calls, with no
intermediate representations. Streams are stateful: a point's meaning
depends on line/polygon context.

- `d3.geoStream(object, stream)` — stream a GeoJSON feature or geometry;
  only geometry is visible to the stream, not feature properties.
- `stream.point(x,y[,z])` — a point; outside a line/polygon it is a Point /
  MultiPoint position, inside it is a control point. Coordinate system is
  implementation-defined (projection streams take spherical degrees).
- `stream.lineStart()` / `stream.lineEnd()` — line or ring bounds; within
  a polygon, rings: first is the exterior (typically clockwise), later
  rings are holes (typically counterclockwise). A ring's redundant closing
  coordinate is implied by lineEnd, not sent as a point: polygon
  `[[0,0],[0,1],[1,1],[1,0],[0,0]]` streams as polygonStart, lineStart,
  point×4 (without the repeat), lineEnd, polygonEnd.
- `stream.polygonStart()` / `stream.polygonEnd()` — polygon bounds.
- `stream.sphere()` — the unit sphere centered at ⟨0,0,0⟩.

## Transforms

Transforms generalize projections: they implement `stream()` and can be
passed to `path.projection`, but only a subset of other projection
methods; they are arbitrary geometric transformations, not spherical-to-
planar projections.

- `d3.geoTransform(methods)` — undefined methods pass through to the output
  stream (`this.stream` inside a method). Examples: reflect y via
  `point(x,y){ this.stream.point(x,-y) }`; affine matrix via
  `point(x,y){ this.stream.point(a*x+b*y+tx, c*x+d*y+ty) }`.
- `d3.geoIdentity()` — scale/translate/clip planar geometry; implements
  `scale`, `translate`, `fitExtent`, `fitSize`, `fitWidth`, `fitHeight`,
  `clipExtent`, `angle`, `reflectX`, `reflectY`.

## Clipping

Two stages, each a stream transformation `fn(stream)`. Pre-clipping
(`preclip`) works in geographic/spherical coordinates (radians):
antimeridian cutting or small-circle clipping. Post-clipping (`postclip`)
works on the plane (pixels), e.g. a bounding rectangle.

- `d3.geoClipAntimeridian` — cut geometries crossing the antimeridian into
  one part per side; typically preclip.
- `d3.geoClipCircle(angle)` — bound geometries by a small circle of radius
  `angle` around the projection center; typically preclip.
- `d3.geoClipRectangle(x0,y0,x1,y1)` — bound geometries by that rectangle;
  typically postclip.
