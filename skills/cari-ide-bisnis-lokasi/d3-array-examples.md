# d3-array — examples, links, and nuances

Examples and links for the vendored `d3-array` README at
`node/node_modules/d3-array/README.md`, which holds the complete concise API.

## JavaScript built-ins to know first

d3-array complements, and does not replace, the built-in
[Array methods](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Array):

- Mutation: `pop` (remove last), `push` (add to end), `reverse`,
  `shift` (remove first), `sort`, `splice` (add/remove), `unshift`
  (add to front).
- Access: `concat` (join arrays/values), `join` (to string), `slice`
  (extract a section), `indexOf` / `lastIndexOf` (first/last occurrence).
- Iteration: `filter`, `forEach`, `every` (all pass), `map`, `some`
  (any passes), `reduce` (left-to-right), `reduceRight` (right-to-left).

## Worked examples

Statistics:

```js
d3.min(["20", "3"]); // "20" (natural order)
d3.min([20, 3]); // 3
d3.max(["20", "3"]); // "3"
d3.max([20, 3]); // 20

const a = [0, 10, 30];
d3.quantile(a, 0); // 0
d3.quantile(a, 0.5); // 10
d3.quantile(a, 1); // 30
d3.quantile(a, 0.25); // 5
d3.quantile(a, 0.75); // 20
d3.quantile(a, 0.1); // 2

d3.fsum([.1, .1, .1, .1, .1, .1, .1, .1, .1, .1]); // 1
d3.sum([.1, .1, .1, .1, .1, .1, .1, .1, .1, .1]); // 0.9999999999999999
d3.fcumsum([1, 1e-14, -1]); // [1, 1.00000000000001, 1e-14]
d3.cumsum([1, 1e-14, -1]); // [1, 1.00000000000001, 9.992e-15]
```

Search:

```js
const array = [{foo: 42}, {foo: 91}];
d3.least(array, (a, b) => a.foo - b.foo); // {foo: 42}
d3.least(array, (a, b) => b.foo - a.foo); // {foo: 91}
d3.least(array, a => a.foo); // {foo: 42}
d3.leastIndex(array, a => a.foo); // 0
d3.greatest(array, a => a.foo); // {foo: 91}
d3.greatestIndex(array, a => a.foo); // 1

const data = [
  {date: new Date(2011, 1, 1), value: 0.5},
  {date: new Date(2011, 2, 1), value: 0.6},
  {date: new Date(2011, 3, 1), value: 0.7},
  {date: new Date(2011, 4, 1), value: 0.8}
];
const bisectDate = d3.bisector(d => d.date).right;
// equivalent comparator form: d3.bisector((d, x) => d.date - x).right
bisectDate(data, new Date(2011, 2, 15)); // 2
```

Comparators, exactly as implemented:

```js
function ascending(a, b) {
  return a < b ? -1 : a > b ? 1 : a >= b ? 0 : NaN;
}
function descending(a, b) {
  return b < a ? -1 : b > a ? 1 : b >= a ? 0 : NaN;
}
```

Transformations:

```js
const data = [
  {name: "jim",   amount: "34.0",   date: "11/12/2015"},
  {name: "carl",  amount: "120.11", date: "11/12/2015"},
  {name: "stacy", amount: "12.01",  date: "01/04/2016"},
  {name: "stacy", amount: "34.05",  date: "01/04/2016"}
];

d3.group(data, d => d.name);
// Map(3) { "jim" => Array(1), "carl" => Array(1), "stacy" => Array(2) }

d3.group(data, d => d.name, d => d.date);
// nested Map: name -> date -> Array

Array.from(d3.group(data, d => d.name));
// [["jim", Array(1)], ["carl", Array(1)], ["stacy", Array(2)]]

Array.from(d3.group(data, d => d.name), ([key, value]) => ({key, value}));
// [{key: "jim", value: Array(1)}, ...]

d3.index(data, d => d.amount); // Map(4), one object per amount
d3.index(data, d => d.name); // throws: two objects share a name

d3.rollup(data, v => v.length, d => d.name);
// Map(3) { "jim" => 1, "carl" => 1, "stacy" => 2 }

d3.rollup(data, v => v.length, d => d.name, d => d.date);
// nested Map: name -> date -> count

// Sort barley varieties by ascending median yield; negate for descending.
d3.groupSort(barley, g => d3.median(g, d => d.yield), d => d.variety);
d3.groupSort(barley, g => -d3.median(g, d => d.yield), d => d.variety);

d3.count([{n: "Alice", age: NaN}, {n: "Bob", age: 18}, {n: "Other"}], d => d.age); // 1

d3.cross([1, 2], ["x", "y"]); // [[1, "x"], [1, "y"], [2, "x"], [2, "y"]]
d3.cross([1, 2], ["x", "y"], (a, b) => a + b); // ["1x", "1y", "2x", "2y"]
d3.merge([[1], [2, 3]]); // [1, 2, 3]
d3.pairs([1, 2, 3, 4]); // [[1, 2], [2, 3], [3, 4]]
d3.pairs([1, 2, 3, 4], (a, b) => b - a); // [1, 1, 1]
d3.permute(["a", "b", "c"], [1, 2, 0]); // ["b", "c", "a"]

const object = {yield: 27, variety: "Manchuria", year: 1931, site: "University Farm"};
d3.permute(object, ["site", "variety", "yield"]); // ["University Farm", "Manchuria", 27]

const random = d3.randomLcg(0.9051667019185816); // from d3-random
const shuffle = d3.shuffler(random);
shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]); // [7, 4, 5, 3, 9, 0, 6, 1, 2, 8]

d3.zip([1, 2], [3, 4]); // [[1, 3], [2, 4]]
```

Floating point in `range` and ticks:

```js
d3.range(0, 1, 0.2); // [0, 0.2, 0.4, 0.6000000000000001, 0.8]
d3.range(0, 1, 1 / 49); // BAD: returns 50 elements
d3.range(49).map(d => d / 49); // GOOD: returns 49 elements
```

Format such values for people with
[d3-format](https://github.com/d3/d3-format) or d3-scale's
`linear.tickFormat`; see also `linear.ticks` in
[d3-scale](https://github.com/d3/d3-scale/blob/master/README.md#linear_ticks).

Iterables and sets:

```js
d3.every(new Set([1, 3, 5, 7]), x => x & 1); // true
d3.some(new Set([0, 2, 3, 4]), x => x & 1); // true
d3.filter(new Set([0, 2, 3, 4]), x => x & 1); // [3]
d3.map(new Set([0, 2, 3, 4]), x => x & 1); // [0, 0, 1, 0]
d3.reduce(new Set([0, 2, 3, 4]), (p, v) => p + v, 0); // 9
d3.reverse(new Set([0, 2, 3, 1])); // [1, 3, 2, 0]
d3.sort(new Set([0, 2, 3, 1])); // [0, 1, 2, 3]
d3.sort(rows, d => d.value);
// = d3.sort(rows, (a, b) => d3.ascending(a.value, b.value))
d3.sort(points, ({x}) => x, ({y}) => y);
// = d3.sort(points, (a, b) => d3.ascending(a.x, b.x) || d3.ascending(a.y, b.y))

d3.difference([0, 1, 2, 0], [1]); // Set {0, 2}
d3.union([0, 2, 1, 0], [1, 3]); // Set {0, 2, 1, 3}
d3.intersection([0, 2, 1, 0], [1, 3]); // Set {1}
d3.superset([0, 2, 1, 3, 0], [1, 3]); // true
d3.subset([1, 3], [0, 2, 1, 3, 0]); // true
d3.disjoint([1, 3], [2, 4]); // true
```

Bins with a linear scale, and date thresholds:

```js
const bin = d3.bin()
    .domain(x.domain())
    .thresholds(x.ticks(20));
const bins = bin(numbers);
```

For date values, a custom threshold generator can return the ticks of a time
scale; see the Observable example below.

## Source and example links

Source lives at <https://github.com/d3/d3-array> (`src/<name>.js` per
function; thresholds under `src/threshold/`). Observable examples:

- extent/min/max: <https://observablehq.com/@d3/d3-extent>
- sum: <https://observablehq.com/@d3/d3-sum>
- mean/median/quantile/variance/deviation:
  <https://observablehq.com/@d3/d3-mean-d3-median-and-friends>
- cumsum: <https://observablehq.com/@d3/d3-cumsum>;
  fsum: <https://observablehq.com/@d3/d3-fsum>;
  fcumsum: <https://observablehq.com/@d3/d3-fcumsum>
- least/greatest: <https://observablehq.com/@d3/d3-least>;
  bisect: <https://observablehq.com/@d3/d3-bisect>;
  bisectCenter: <https://observablehq.com/@d3/multi-line-chart>;
  quickselect: <https://observablehq.com/@d3/d3-quickselect>;
  ascending/descending: <https://observablehq.com/@d3/d3-ascending>
- group/rollup: <https://observablehq.com/@d3/d3-group-d3-rollup>;
  index: <https://observablehq.com/@d3/d3-group>;
  groupSort: <https://observablehq.com/@d3/d3-groupsort>;
  count: <https://observablehq.com/@d3/d3-count>;
  cross: <https://observablehq.com/@d3/d3-cross>;
  merge: <https://observablehq.com/@d3/d3-merge>;
  pairs: <https://observablehq.com/@d3/d3-pairs>;
  permute: <https://observablehq.com/@d3/d3-permute>;
  shuffle: <https://observablehq.com/@d3/d3-shuffle>;
  ticks: <https://observablehq.com/@d3/d3-ticks>;
  range: <https://observablehq.com/@d3/d3-range>;
  transpose/zip: <https://observablehq.com/@d3/d3-transpose>
- bin and thresholds: <https://observablehq.com/@d3/d3-bin>;
  binning dates: <https://observablehq.com/@d3/d3-bin-time-thresholds>
- InternMap/InternSet: <https://github.com/mbostock/internmap>,
  example <https://observablehq.com/d/d4c5f6ad343866b9>
- quickselect algorithm: <https://github.com/mourner/quickselect>
- Fisher–Yates shuffle: <https://bost.ocks.org/mike/shuffle/>
- Histogram background:
  <https://en.wikipedia.org/wiki/Histogram#Mathematical_definition>,
  example <http://bl.ocks.org/mbostock/3048450>
- Quantile R-7 method: <https://en.wikipedia.org/wiki/Quantile>
- Welford's algorithm:
  <https://en.wikipedia.org/wiki/Algorithms_for_calculating_variance>;
  sample variance: <http://mathworld.wolfram.com/SampleVariance.html>
- Cartesian product: <https://en.wikipedia.org/wiki/Cartesian_product>;
  matrix transpose: <http://en.wikipedia.org/wiki/Transpose>;
  SameValueZero equality:
  <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness>
