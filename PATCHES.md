# Wildlife Tools and image review

- [Store one image per feature record and skip photo reads on cache hits](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...35386cbc0eb94cc0a2c950acb87b21213c2e4648) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...35386cbc0eb94cc0a2c950acb87b21213c2e4648.patch)

A cached tensor could carry its entire batch into every record. On four images with DINOv2 I measured 6,438,912 vs 81,920 bytes in the feature database. Old entries are still readable. The cache remains opt-in.

## Other changes

Open a project to see individual diffs. Each patch link gives you the commits for that change. Some are alternatives or build on earlier work, as marked.

<details>
<summary>wildlife-tools</summary>

- [Use a flag per pair when planning cached matches](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...651d85615d520db1dd971c9f9b49ecd48a562d1e) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...651d85615d520db1dd971c9f9b49ecd48a562d1e.patch)
- [Return NumPy label arrays for nearest-neighbor lookup](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...80278fc19219b28a8482e6eb8eb9f005e21f3cca) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...80278fc19219b28a8482e6eb8eb9f005e21f3cca.patch)
- [Reduce intermediate votes without changing tie order](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...2c10cf85988d81be323a1d3a8aadd90ac1e51a49) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...2c10cf85988d81be323a1d3a8aadd90ac1e51a49.patch)
- [Build metadata masks in row order after filtering or sorting](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...6658957b0d78843303fcc493e5aeee7ce1573298) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...6658957b0d78843303fcc493e5aeee7ce1573298.patch)
- [Keep unscored pairs out of the shortlist budget](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...ad5bcc1b80b2d45d591049b4bc6a010decaf79ad) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...ad5bcc1b80b2d45d591049b4bc6a010decaf79ad.patch)
- [Exclude unscored neighbors from identity votes](https://github.com/cheezeeerd/wildlife-tools/compare/ad5bcc1b80b2d45d591049b4bc6a010decaf79ad...7b322fbfb5a4c9ca4fa545bedcfe0b8eefcb8969) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/ad5bcc1b80b2d45d591049b4bc6a010decaf79ad...7b322fbfb5a4c9ca4fa545bedcfe0b8eefcb8969.patch)<br>
  Alternative for deciding what to return when a query has no valid match. Follows the shortlist change and overlaps classifier ranking.
- [Include the full object bounds when cropping masked images](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...16c39dafaa17f4e9503031807d8ce9b79147172c) · [patch](https://github.com/cheezeeerd/wildlife-tools/compare/b0535f12811659ed1171dca33ab7f50e53964ebe...16c39dafaa17f4e9503031807d8ce9b79147172c.patch)<br>
  For the older loader on main. Recompute image features and matches if the pixels change.

</details>

<details>
<summary>turtle_re_id</summary>

- [Keep the last complete detection cache on a failed save](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...ebfda294a8358c98e6031c4c04b889b96be589c9) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...ebfda294a8358c98e6031c4c04b889b96be589c9.patch)<br>
  The original CSV survived interrupted writes with 9,375 rows.
- [Retry failed detections while keeping genuine empty predictions](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...734a9cbae952b0dc95b300dac422c1a06c140905) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...734a9cbae952b0dc95b300dac422c1a06c140905.patch)<br>
  Includes the safe save fix. Needs detection outcomes from wildlife-datasets on the matching API. Old blank rows are ambiguous.
- [Skip unavailable body parts in the matching notebooks](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...01096b316803e8518160e32280e72ff3954ca3c4) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...01096b316803e8518160e32280e72ff3954ca3c4.patch)
- [Keep numeric labels and distinct image pairs through prediction export](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...3fb82e4640dad3fdda3e85bdd16d25d1d70c4608) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...3fb82e4640dad3fdda3e85bdd16d25d1d70c4608.patch)
- [Open a completed similarity grid without loading the model](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...48fb8a700cb04350f2885d1bb2376ec52d6016ce) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...48fb8a700cb04350f2885d1bb2376ec52d6016ce.patch)
- [Apply score_min to both Turtlewatch Egypt sources](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...ab82ab60e64dcf4ef352b161e7f50d058e9d910d) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/bcd0d5c58e0447a5e5043f87b1772255127bdef9...ab82ab60e64dcf4ef352b161e7f50d058e9d910d.patch)
- [Count inferred and repeated decisions in simulated reviews](https://github.com/cheezeeerd/turtle_re_id/compare/4624261d489125f0fe1858c1e618fe2661fa5bb4...013f97846357b38b8a5b03491bd6b121fb23afda) · [patch](https://github.com/cheezeeerd/turtle_re_id/compare/4624261d489125f0fe1858c1e618fe2661fa5bb4...013f97846357b38b8a5b03491bd6b121fb23afda.patch)<br>
  Based on Turtle Re-ID 16.

</details>

<details>
<summary>wildlife-datasets</summary>

- [Keep photo IDs intact when loading saved or empty detections](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...a117fe7b4937721d606cd81210c9c04e02d80ff0) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...a117fe7b4937721d606cd81210c9c04e02d80ff0.patch)
- [Distinguish empty detections from model errors](https://github.com/cheezeeerd/wildlife-datasets/compare/a117fe7b4937721d606cd81210c9c04e02d80ff0...b9bb8d02e82d1bad1d8f355eb743571b3a3af630) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/a117fe7b4937721d606cd81210c9c04e02d80ff0...b9bb8d02e82d1bad1d8f355eb743571b3a3af630.patch)<br>
  Follows the detection loader change.
- [Count recordings in context and measure time spans for known animals](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...cf853d02f57532622e8d48752d0e8fdd349380c3) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...cf853d02f57532622e8d48752d0e8fdd349380c3.patch)<br>
  Depends on how repeated recording IDs should be counted. See [issue 67](https://github.com/WildlifeDatasets/wildlife-datasets/issues/67).
- [Avoid rescanning the split for each identity in reports](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...afa251e394080291d61574fa252e42f31daf6134) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...afa251e394080291d61574fa252e42f31daf6134.patch)
- [Group each animal’s observations by day once for time splits](https://github.com/cheezeeerd/wildlife-datasets/compare/b0658c27632b0150f49b4716e02bac5a2360e903...eb9e562e40e253d3700951faccea47fa71060c8a) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/b0658c27632b0150f49b4716e02bac5a2360e903...eb9e562e40e253d3700951faccea47fa71060c8a.patch)<br>
  Based on Wildlife Datasets 102.
- [Match downloaded masks without building a Series for every row](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...b9f7316911d674979e06427e5e25378d5bd43b8e) · [patch](https://github.com/cheezeeerd/wildlife-datasets/compare/80459b40b779aaa32720b9da601e70043d8f6c1b...b9f7316911d674979e06427e5e25378d5bd43b8e.patch)

</details>

<details>
<summary>image-comparator</summary>

- [Keep the last good answer file after failed writes and check unreadable photos](https://github.com/cheezeeerd/image-comparator/compare/8b5e9789db63b5029516275c57e09209c3fc7fd3...10602b620cfb8418e1eb5377f399c1250e8e152a) · [patch](https://github.com/cheezeeerd/image-comparator/compare/8b5e9789db63b5029516275c57e09209c3fc7fd3...10602b620cfb8418e1eb5377f399c1250e8e152a.patch)<br>
  Based on Image Comparator 7 and 8 together.
- [Skip to the next unresolved encounter or body part](https://github.com/cheezeeerd/image-comparator/compare/10602b620cfb8418e1eb5377f399c1250e8e152a...c07a648c77874394608b2d0e7bac79f5e2dc5c76) · [patch](https://github.com/cheezeeerd/image-comparator/compare/10602b620cfb8418e1eb5377f399c1250e8e152a...c07a648c77874394608b2d0e7bac79f5e2dc5c76.patch)<br>
  Follows answer protection.
- [Find numeric IDs and cycle to a different head photo on the first press](https://github.com/cheezeeerd/image-comparator/compare/b2de9391f6ab92240cb87122a41a8afbc10c02e0...a3b54862400c063f36f8181fb15f886d1f0da07b) · [patch](https://github.com/cheezeeerd/image-comparator/compare/b2de9391f6ab92240cb87122a41a8afbc10c02e0...a3b54862400c063f36f8181fb15f886d1f0da07b.patch)

</details>

<details>
<summary>WildlifeRuler</summary>

- [Avoid full distance tables when tracing shell centerlines](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...49f740f5b3166c93c4748120b62defbc134208b5) · [patch](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...49f740f5b3166c93c4748120b62defbc134208b5.patch)
- [Handle non-RGB images and thin crops](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...a2df59f18f157c773b6d3797eac9dd5c806156cf) · [patch](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...a2df59f18f157c773b6d3797eac9dd5c806156cf.patch)
- [Check short curves before smoothing and reporting a length](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...6d0404d5ab3a216d02a9f0b8f012cf153c355fb2) · [patch](https://github.com/cheezeeerd/WildlifeRuler/compare/0fe7632e9547382286740474af8a40f5dc62121f...6d0404d5ab3a216d02a9f0b8f012cf153c355fb2.patch)

</details>

<details>
<summary>visual-abstract</summary>

- [Read Figma image placements independently of SVG attribute order](https://github.com/cheezeeerd/visual-abstract/compare/45d310f71a27e40e0c419c74c7525a23cb005a65...8e3f7f41f7d005e6423142ab8361a75c02af8ee8) · [patch](https://github.com/cheezeeerd/visual-abstract/compare/45d310f71a27e40e0c419c74c7525a23cb005a65...8e3f7f41f7d005e6423142ab8361a75c02af8ee8.patch)

</details>
