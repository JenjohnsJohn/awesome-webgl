# awesome-webgl

WebGL resources and an evaluation exercise.

**Developer preview · MIT**

## Reference shelf

- [developer.mozilla.org/en-US/docs/Web/API/WebGL_API](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)
- [webgl2fundamentals.org](https://webgl2fundamentals.org/)
- [www.khronos.org/webgl](https://www.khronos.org/webgl/)
- [threejs.org](https://threejs.org/)

## Practical comparison

Render a triangle and handle a context restoration by recreating buffers and shaders.

Compare a minimal shader pipeline with a scene library for one mesh.

Record both implementations, input fixtures, exact versions and observed results in a pull request. The [resource file](resources.json) is searchable with `python3 check.py keyword`. Checks validate local formatting and README coverage. External availability and versions need separate review.

## Check locally

```sh
python3 check.py
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
