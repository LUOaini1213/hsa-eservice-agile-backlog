# Prototype under test

These four files (`index.html`, `app.js`, `rules.js`, `styles.css`) are an unmodified copy of `docs/` from [LUOaini1213/hsa-eservice-ux-review](https://github.com/LUOaini1213/hsa-eservice-ux-review) at commit `e55ecbcc32ec5d9fcc6ff3e49ae9e6b94c9f8390` (MIT licence, same author). The live version is at <https://luoaini1213.github.io/hsa-eservice-ux-review/>.

It is copied rather than fetched so the executable acceptance tests run against a fixed, known version with no network access. `tests/test_static.py` checks the copy against the SHA-256 values below; if the review's prototype changes, copy it again, update the hashes and re-run the acceptance tests.

The prototype is an independent concept, not an HSA service; its rules were transcribed from HSA's public pages as read on 15 October 2026 and are not regulatory advice.

| SHA-256 | File |
|---|---|
| `8b8c50e20539e59034fd490e12abf04a085dfce971d2a759ee958a2da342b79a` | `app.js` |
| `f32839f08d43aeccf857668ddfd44322644ba677c27cc6b08c33b9dc23dbdc30` | `index.html` |
| `34ed97d0f986ecd12eaba5aca4eb1bc86dc06f35a6627af395f6058eae6fb18a` | `rules.js` |
| `fef75ff2ec6d0a11e2a79c9446cd4d6ea165555e2603662e9dff71f2430dbcc6` | `styles.css` |
