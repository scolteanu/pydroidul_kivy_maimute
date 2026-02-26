// overlay_shader.glsl
// Draws 14 red pixels: 7 in a row + 7 directly underneath.

---VERTEX SHADER---
#ifdef GL_ES
    precision highp float;
#endif

// Pixel coordinates (x, y) in screen space
attribute vec2 a_pos;

// Screen resolution in pixels, set from Python
uniform vec2 u_resolution;

void main(void) {
    // Convert pixel coords -> clip space (-1..1)
    vec2 ndc = (a_pos / u_resolution) * 2.0 - 1.0;
    // Kivy's origin is bottom-left and so is gl_FragCoord, so no Y flip needed

    gl_Position = vec4(ndc, 0.0, 1.0);

    // Most mobiles clamp point size to 1 anyway (1 pixel), which is what we want
    gl_PointSize = 1.0;
}

---FRAGMENT SHADER---
#ifdef GL_ES
    precision highp float;
#endif

void main(void) {
    // solid red pixels
    gl_FragColor = vec4(1.0, 1.0, 0.0, 1.0);
}
