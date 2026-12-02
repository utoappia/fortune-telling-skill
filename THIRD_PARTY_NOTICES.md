# Third-party notices

This skill is MIT-licensed (see `LICENSE`). It includes data from the sources below, which keep their own terms.

## GeoNames (the gazetteer, `shared/cities/`)
Cities with more than 15,000 people, with their admin-1 and country names, from the GeoNames geographical database
(https://www.geonames.org/), licensed under the Creative Commons Attribution 4.0 License
(https://creativecommons.org/licenses/by/4.0/). The data was reformatted into a tab-separated table, stored in pieces.

## astronomia (the Moon's ELP/MPP02 series)
The Moon's series (ELP/MPP02, Chapront & Francou 2003, fitted to DE405) were converted from the `astronomia` package,
version 4.3.0 (https://github.com/commenthol/astronomia), under this license:

```
The MIT License (MIT)

Copyright (c) 2013 Sonia Keys
Copyright (c) 2016 Commenthol

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of
the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS
FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER
IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN
CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

## Public data (no license terms)
- Planets: VSOP87D (P. Bretagnon and G. Francou, IMCCE), truncated at 1e-7 rad.
- Pluto, Chiron, Ceres, Pallas, Juno, Vesta and Eris: osculating elements from NASA/JPL Horizons.
- Nutation: the IAU 1980 series (as printed in Meeus, *Astronomical Algorithms*, table 22.A).
- ΔT: the spline coefficients of Stephenson, Morrison & Hohenkerk (2016), *Proc. R. Soc. A* 472: 20160404, Table S15
  (2020 update), as distributed with Skyfield (https://rhodesmill.org/skyfield/); measured values from IERS/USNO.
- Fixed stars: the Yale Bright Star Catalogue, 5th edition (public domain).

## Books
The `references/` files are the author's own summaries. They cite their sources by author and page. Classical texts
are quoted from public-domain editions; modern books are paraphrased, with short quotations for citation. The books
themselves are not included, and this license grants no rights to them.
