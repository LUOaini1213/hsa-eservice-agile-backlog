# Prototype under test

These four files (`index.html`, `app.js`, `rules.js`, `styles.css`) are an unmodified copy of `docs/` from [LUOaini1213/hsa-eservice-ux-review](https://github.com/LUOaini1213/hsa-eservice-ux-review) at commit `644431a11ee0ada7228a50346fb56875b3928e0f` (MIT licence, same author). The live version is at <https://luoaini1213.github.io/hsa-eservice-ux-review/>.

It is copied rather than fetched so the executable acceptance tests run against a fixed, known version with no network access. `tests/test_static.py` checks the copy against the SHA-256 values below; if the review's prototype changes, copy it again, update the hashes and re-run the acceptance tests.

The prototype is an independent concept, not an HSA service; its rules were transcribed from HSA's public pages as read on 15 October 2026 and are not regulatory advice.

| SHA-256 | File |
|---|---|
| `8b8c50e20539e59034fd490e12abf04a085dfce971d2a759ee958a2da342b79a` | `app.js` |
| `f32839f08d43aeccf857668ddfd44322644ba677c27cc6b08c33b9dc23dbdc30` | `index.html` |
| `e5f3aaac9b2bf7ee55615740a26b0cadedb6b17dc3ced73129ae2820efb0db00` | `rules.js` |
| `fef75ff2ec6d0a11e2a79c9446cd4d6ea165555e2603662e9dff71f2430dbcc6` | `styles.css` |
