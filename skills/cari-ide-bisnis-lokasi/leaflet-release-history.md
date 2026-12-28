# Leaflet release history (condensed)

Per-release API additions, breaking changes, and behaviour changes for the
vendored Leaflet 1.9.4, newest release first. The 1.9.4 fixes
and the main 1.8–1.9.3 changes are in
`node/node_modules/leaflet/CHANGELOG.md`; this file holds the earlier history
and the remaining 1.8–1.9.3 details. Changes without an author notice in the
original changelog were by @mourner.

## 1.8–1.9.3 details

- **1.9.3 (2022-11-18)** — Scale control text may overflow its container and
  matches attribution transparency. Fixes: `setMaxBounds(map.getBounds())`
  wobble, `latLngsToCoords()` returning passed references, keyboard
  `worldCopyJump` consistency.
- **1.9.2 (2022-10-04)** — Fixes: canvas-renderer tooltip error, marker popup
  position when several markers share one popup.
- **1.9.0 (2022-09-21)** — An ESM entrypoint with the Leaflet global was exposed
  here and dropped again in 1.9.2. `getCenter()` calculation moved to
  `PolyUtil`/`LineUtil`; tooltip accessibility improved; redundant
  `role="presentation"` removed from image tiles. Fixes include invalid GeoJSON
  on unbalanced arrays, two-step mouse-wheel zoom, `map.getCenter()` returning
  a mutable object, popup close button changing the URL, and `min/maxZoom`
  with `detectRetina`.
- **1.8.0 (2022-04-18)** — `Class.include` no longer overwrites `options`;
  `Class.extend` no longer modifies the source props object; legacy Android
  hacks removed; `Browser.touch` detection improved. `DivOverlay`/`Tooltip`
  are `interactive`. New options/methods: `Marker` `autoPanOnFocus`,
  `TileLayer` `referrerPolicy`, `VideoOverlay` `playsInline`,
  `ImageOverlay.getCenter`, `tileabort` event, `Icon` `crossOrigin`.
  Accessibility: larger default fonts, keyboard outlines kept, zoom/layers
  controls expose state to screen readers, Ukrainian flag in default
  attribution. Notable fixes: vector drift on drag-then-zoom, rapid-zoom
  glitches, marker jump while zooming, `noConflict`, empty popup content,
  `latLngToCoords` array form.

## 1.7 – 1.4

- **1.7.1 (2020-09-04)** — Build fix for uglifyjs v3.
- **1.7.0 (2020-09-03)** — `VideoOverlay` `muted` option; `featureGroup` factory
  takes `options`. Passive `touchstart`/`touchend` listeners; better
  `PointerEvents` detection. Fixes include canvas not clearing on zoom, tile
  flicker at `maxNativeZoom === maxZoom`, `GridLayer` zoom loading, `tooltipAnchor`.
- **1.6.0 (2019-11-17)** — `GeoJSON.resetStyle` callable without an argument;
  `markersInheritOptions` option on `L.GeoJSON`; `CircleMarker` `move` event carries
  `oldLatLng`; passive listeners. Fixes: `Util.formatNum` performance, `className`
  in `SVGOverlay`/`VideoOverlay`, dblclick with Pointer+Touch events.
- **1.5.1 (2019-05-08)** — Module export regression fix.
- **1.5.0 (2019-05-08)** — `VideoOverlay` `keepAspectRatio`; map `keydown`/`keyup`
  events; `Marker` `shadowPane` and `getIcon`; new `L.SVGOverlay` class; `DivIcon`
  `html` accepts an Element. Fixes: layers-control radios with multiple maps,
  canvas polyline mouseover, `formatNum` rounding, marker opacity crash without icon.
- **1.4.0 (2018-12-30)** — `Map.panInside` added. No redraw in `TileLayer.setUrl()`
  when the URL is unchanged; layers control uses `section` instead of `form`.
  Fixes: `autoPan` during pan animation, non-numeric canvas dash arrays.

## 1.3 – 1.0

- **1.3.4 (2018-08-21)** — Unprefixed `cursor: grab`; canvas `dashArray` accepts
  comma/space strings. **1.3.3 (2018-07-18)** — `module` field removed from
  `package.json`. **1.3.2 (2018-07-17)** — `use-credentials` CORS option on
  `ImageOverlay`/`TileLayer`; ES module build added (entrypoint later dropped in
  1.9.2). **1.3.1 (2018-01-18)** — `TileLayer` URL regression fix.
- **1.3.0 (2018-01-15)** — `tolerance` option on `L.Renderer`; `Marker` `autoPan`;
  `Popup` `closeOnEscapeKey`; `Util.formatNum` defaults to 6 decimals;
  `zoomlevelschange` on `setMinZoom`/`setMaxZoom`; `LayerGroup` accepts options;
  `ImageOverlay` accepts an image element; outdated tile requests cancelled.
- **1.2.0 (2017-08-08)** — `L.LineUtil.isFlat` public; `ImageOverlay.setBounds`
  accepts an array; `VideoOverlay` accepts a video element; `addLayer` throws for
  non-`Layer` values.
- **1.1.0 (2017-06-27)** — `L.VideoOverlay` class; `toGeoJSON` defaults to six
  decimals (settable); `nonBubblingEvents` documented boolean; `L.transformation`
  factory; `L.Mixin.Events` deprecated; ES6 modules/Rollup build; `ImageOverlay`
  z-index, `error` event, `className`.
- **1.0.3 (2017-01-23)** — `L.CRS.WrapLatLngBounds` added; `Map.getSize()` returns
  `0` instead of `NaN` in non-graphical environments.
- **1.0.2 (2016-11-21)** — `Control.Layers` `sortLayers`; canvas `bringToFront`/
  `bringToBack`; `TileLayer` `minNativeZoom`.
- **1.0.1 (2016-09-30)** — IE8 vector and Webpack CSS fixes.
- **1.0.0 (2016-09-26)** — Deprecated `Popup` `zoomanimated` option removed;
  tooltips can be created without a source layer; icon default path detected via CSS.
- **1.0 rc1–rc3 / beta1–beta2 (2015-07 – 2016-08)** — The 1.0 architecture:
  common `Layer` base class with `add`/`remove` events and `remove()`, `pane`
  option and `map.createPane`, `GridLayer` under `TileLayer` (replacing
  `TileLayer.Canvas`), switchable SVG/Canvas `Renderer` layers, `Evented` class,
  fractional zoom, `map.flyTo`, `preferCanvas` map option (replacing
  `L_PREFER_CANVAS`), `interactive` (renamed from `clickable`), `Tooltip` class,
  CRS `wrapLat`/`wrapLng`/`infinite`/`unproject`, `CRS.Earth`, `map.distance`,
  `maxBoundsViscosity`, `Popup` `autoClose`, `L.circle` radius as an option.
  Removed: `MultiPolyline`/`MultiPolygon` (handled by `Polyline`/`Polygon`),
  `spliceLatLngs`, `Map` `tilelayersload`, popup `open`/`close` events.

## 0.7 – 0.1

- **0.7.7 (2015-10-26)** — iOS pinch-zoom tile and IE10 msPointer regressions fixed.
  0.7.6 was skipped (broken build published to npm). **0.7.5/0.7.4 (2015-09)** —
  markercluster animation and Chrome tile-loading regressions fixed.
  **0.7.3–0.7.1 (2013-12 – 2014-05)** — Bower/component support; fractional-zoom
  and Chrome-32 mouse-shift fixes.
- **0.7 (2013-11-18)** — IE11 touch; `TileLayer` `maxNativeZoom` (upscale tiles)
  and `tileloadstart`; `Marker` `alt` option and `getPopup`; `Path` `className`,
  `lineCap`, `lineJoin`; `Popup` `update`/`getContent`/`getLatLng`; IE6 support
  dropped, `leaflet.ie.css` merged into `leaflet.css`.
- **0.6.4–0.6.1 (2013-06 – 2013-07)** — `fitBounds`/`setMaxBounds` freeze and
  mouse-coordinate regressions fixed.
- **0.6 (2013-06-26)** — Polyline editing moved to the Leaflet.draw plugin;
  `toGeoJSON` on layer types; `GeoJSON` `coordsToLatLng`; `LayerGroup`
  `hasLayer`/`getLayers`/`getLayer`; view methods accept animation options;
  `fitBounds` padding; `map.remove()`; AMD support; `once`/`off` aliases;
  coordinates as `{lat, lng}` objects.
- **0.5.1 (2013-02-06)** — GeoJSON FeatureCollection-array regression fixed.
- **0.5 (2013-01-17)** — ⚠️ `LatLng` no longer wraps/clamps by default (use
  `LatLng.wrap()`); `worldCopyJump` off by default. Retina marker icons
  (`iconRetinaUrl`/`shadowRetinaUrl`), `Class.addInitHook`, `Map.whenReady`,
  `CRS.Simple`, `Map.eachLayer`, `TileLayer` `bounds`.
- **0.4.5–0.4.1 (2012-07 – 2012-10)** — Zoom-animation and marker-shadow fixes;
  `GeoJSON.setStyle` accepts a function, `resetStyle(layer)`, layer `feature`
  property.
- **0.4 (2012-07-30)** — Factory methods (`L.map` for `new L.Map`), `addTo` on
  layers, array-form coordinates; `DivIcon`, `Rectangle`, scale control, keyboard
  navigation, panning inertia; GeoJSON `style`/`filter`/`onEachFeature` options;
  `Icon` properties became an options object; control positions as strings
  (`'topleft'`); `tms: true` (was `scheme: 'tms'`); `L.version` (was `L.VERSION`).
- **0.3.1 (2012-02-14)** — Default marker icon and iOS tile-flicker regressions.
- **0.3 (2012-02-13)** — Canvas vector backend, `Control.Layers`, `maxBounds`,
  `LatLng.distanceTo`, `boxZoom` (renamed from `shiftDragZoom`).
- **0.2.1 (2011-06-18)** — `TileLayer.Canvas` regression fixed.
- **0.2 (2011-06-17)** — WMS (`TileLayer.WMS`), projections EPSG:3857/4326/3395
  via the map `crs` option, GeoJSON layer, `LayerGroup`/`FeatureGroup`,
  zoom-dependent `Circle` (meters) vs permanent-size `CircleMarker`.
- **0.1 (2011-05-13)** — Initial Leaflet release.
